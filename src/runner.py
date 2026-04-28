import argparse
import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import torch
from tqdm import tqdm
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

from dataset import label_id_to_name, load_or_prepare_dataset
from evaluate import evaluate_predictions, save_metrics_table
from plot_results import plot_accuracy_by_prompt
from prompts import SYSTEM_PROMPT, get_prompt_templates


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run prompt engineering experiments on SST-2 sentiment classification."
    )
    parser.add_argument(
        "--models",
        nargs="+",
        default=["google/flan-t5-small", "google/flan-t5-base"],
        help="Local Hugging Face model IDs to evaluate.",
    )
    parser.add_argument(
        "--sample-size",
        type=int,
        default=200,
        help="Number of SST-2 examples to evaluate.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for dataset sampling.",
    )
    parser.add_argument(
        "--dataset-csv",
        type=Path,
        default=Path("data/sst2_subset.csv"),
        help="Path for cached dataset subset.",
    )
    parser.add_argument(
        "--results-dir",
        type=Path,
        default=Path("results"),
        help="Directory for outputs.",
    )
    parser.add_argument(
        "--max-samples-per-run",
        type=int,
        default=0,
        help="Optional cap for quick debugging. 0 means no cap.",
    )
    parser.add_argument(
        "--force-refresh-dataset",
        action="store_true",
        help="Regenerate dataset subset even if cached file exists.",
    )
    parser.add_argument(
        "--max-new-tokens",
        type=int,
        default=32,
        help="Maximum generated tokens for each model response.",
    )
    return parser.parse_args()


def _extract_label(response_text: str) -> str:
    text = response_text.strip().lower()

    json_match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    if json_match:
        try:
            payload = json.loads(json_match.group(0))
            label = str(payload.get("label", "")).strip().lower()
            if label in {"positive", "negative"}:
                return label
        except json.JSONDecodeError:
            pass

    label_match = re.search(r"label\s*:\s*(positive|negative)", text)
    if label_match:
        return label_match.group(1)

    if "positive" in text and "negative" not in text:
        return "positive"
    if "negative" in text and "positive" not in text:
        return "negative"

    return "unknown"


def _build_local_pipeline(model_name: str) -> Dict[str, Any]:
    """Load tokenizer and model for seq2seq generation (Flan-T5)."""
    device = 0 if torch.cuda.is_available() else -1
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    if device == 0:
        model = model.cuda()
    return {"tokenizer": tokenizer, "model": model, "device": device}


def _call_model(model_pipeline: Dict[str, Any], system_prompt: str, user_prompt: str, max_new_tokens: int) -> str:
    """Generate response using seq2seq model."""
    tokenizer = model_pipeline["tokenizer"]
    model = model_pipeline["model"]
    
    # Tokenize input
    inputs = tokenizer(user_prompt, return_tensors="pt", truncation=True, max_length=512)
    if model_pipeline["device"] == 0:
        inputs = {k: v.cuda() for k, v in inputs.items()}
    
    # Generate output
    output_ids = model.generate(
        **inputs,
        max_new_tokens=max_new_tokens,
        do_sample=False,
        num_beams=1,
    )
    
    # Decode and return
    generated_text = tokenizer.decode(output_ids[0], skip_special_tokens=True).strip()
    return generated_text


def run_experiments(args: argparse.Namespace) -> Dict[str, Path]:
    dataset_df = load_or_prepare_dataset(
        dataset_csv_path=args.dataset_csv,
        sample_size=args.sample_size,
        seed=args.seed,
        force_refresh=args.force_refresh_dataset,
    )

    if args.max_samples_per_run > 0:
        dataset_df = dataset_df.head(args.max_samples_per_run).copy()

    templates = get_prompt_templates()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    args.results_dir.mkdir(parents=True, exist_ok=True)
    raw_output_path = args.results_dir / f"raw_predictions_{timestamp}.jsonl"
    predictions_csv_path = args.results_dir / f"predictions_{timestamp}.csv"
    metrics_csv_path = args.results_dir / f"metrics_{timestamp}.csv"

    records: List[Dict[str, str]] = []
    model_pipelines: Dict[str, Any] = {}

    total_calls = len(args.models) * len(templates) * len(dataset_df)
    progress = tqdm(total=total_calls, desc="Inference calls")

    with raw_output_path.open("w", encoding="utf-8") as fp:
        for model in args.models:
            if model not in model_pipelines:
                model_pipelines[model] = _build_local_pipeline(model)

            for template in templates:
                for _, row in dataset_df.iterrows():
                    text = row["text"]
                    gold_label = label_id_to_name(int(row["label"]))
                    user_prompt = template.instruction.format(text=text)

                    raw_response = _call_model(
                        model_pipeline=model_pipelines[model],
                        system_prompt=SYSTEM_PROMPT,
                        user_prompt=user_prompt,
                        max_new_tokens=args.max_new_tokens,
                    )
                    predicted = _extract_label(raw_response)

                    result = {
                        "model": model,
                        "prompt": template.name,
                        "text": text,
                        "gold_label": gold_label,
                        "predicted_label": predicted,
                        "raw_response": raw_response,
                    }

                    fp.write(json.dumps(result, ensure_ascii=True) + "\n")
                    records.append(result)
                    progress.update(1)

    progress.close()

    predictions_df = pd.DataFrame(records)
    predictions_df.to_csv(predictions_csv_path, index=False)

    valid_predictions_df = predictions_df[
        predictions_df["predicted_label"].isin(["positive", "negative"])
    ].copy()

    metrics_df = evaluate_predictions(valid_predictions_df)
    save_metrics_table(metrics_df, metrics_csv_path)

    # Auto-generate the latest accuracy plot for convenience.
    try:
        output_plot = args.results_dir / "accuracy_plot_latest.png"
        plot_accuracy_by_prompt(metrics_csv_path, output_plot)
        print(f"- accuracy_plot: {output_plot}")
    except Exception as e:
        print(f"Warning: failed to generate plot: {e}")

    return {
        "raw_output_path": raw_output_path,
        "predictions_csv_path": predictions_csv_path,
        "metrics_csv_path": metrics_csv_path,
    }


def main() -> None:
    args = parse_args()
    output_paths = run_experiments(args)

    print("Experiment complete. Files generated:")
    for name, path in output_paths.items():
        print(f"- {name}: {path}")


if __name__ == "__main__":
    main()
