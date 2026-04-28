from pathlib import Path

import pandas as pd
from sklearn.metrics import accuracy_score, precision_recall_fscore_support


def evaluate_predictions(predictions_df: pd.DataFrame) -> pd.DataFrame:
    rows = []

    grouped = predictions_df.groupby(["model", "prompt"], dropna=False)
    for (model, prompt), group in grouped:
        y_true = group["gold_label"]
        y_pred = group["predicted_label"]

        acc = accuracy_score(y_true, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(
            y_true,
            y_pred,
            average="binary",
            pos_label="positive",
            zero_division=0,
        )

        rows.append(
            {
                "model": model,
                "prompt": prompt,
                "n_samples": len(group),
                "accuracy": acc,
                "precision": precision,
                "recall": recall,
                "f1": f1,
            }
        )

    return pd.DataFrame(rows).sort_values(by=["accuracy", "f1"], ascending=False)


def save_metrics_table(metrics_df: pd.DataFrame, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    metrics_df.to_csv(output_path, index=False)
