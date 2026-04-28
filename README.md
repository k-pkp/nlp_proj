# Applied NLP Mini Project - Option B (LLM Prompt Engineering)

This project is a complete starter for your course requirement under **Option B: Apply LLMs**.

## Problem
We solve binary sentiment classification on a small subset of SST-2 (GLUE): classify each sentence as `positive` or `negative`.

## Method
We evaluate multiple prompt-engineering strategies across local Hugging Face LLMs:
- `zero_shot_direct`
- `few_shot_3_examples`
- `cot_then_label`
- `constraint_json`

Default models:
- `google/flan-t5-small`
- `google/flan-t5-base`

## Project Structure

- `src/runner.py`: main experiment runner
- `src/prompts.py`: prompt templates
- `src/dataset.py`: dataset sampling and caching
- `src/evaluate.py`: metric computation
- `src/plot_results.py`: result visualization helper
- `report/report_template.md`: report draft aligned with grading rubric
- `results/`: timestamped CSV/JSONL outputs plus the latest plot
 - `results/`: timestamped CSV/JSONL outputs

## What The Project Does

This project compares prompt-engineering strategies for SST-2 sentiment classification using local FLAN-T5 models. The question is: how much does prompt design change the output quality when the underlying model stays fixed?

The experiments compare:
- `zero_shot_direct`
- `few_shot_3_examples`
- `cot_then_label`
- `constraint_json`

The code runs each prompt against:
- `google/flan-t5-small`
- `google/flan-t5-base`

It then saves raw predictions, cleaned predictions, and metrics so you can inspect both the outputs and the scores.

## Setup

1. Create and activate the virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Optional: add a Hugging Face token for faster downloads and fewer rate-limit issues:

```bash
export HF_TOKEN=your_token_here
```

If you prefer a persistent shell setup, put that export in your shell profile.

## Run Experiments

To reproduce the results used in this workspace, run:

```bash
python src/runner.py --sample-size 200 --models google/flan-t5-small google/flan-t5-base
```

That writes three files into `results/` with a timestamp:
- `raw_predictions_*.jsonl`
- `predictions_*.csv`
- `metrics_*.csv`

Quick smoke test:

```bash
python src/runner.py --sample-size 20 --max-samples-per-run 20 --models google/flan-t5-small
```

Full default run:

```bash
python src/runner.py
```

Custom models:

```bash
python src/runner.py --models google/flan-t5-small google/flan-t5-base
```

## Inspect Results

After a run, inspect the latest outputs in `results/`:
- `metrics_*.csv`: prompt/model scores sorted by accuracy and F1
- `predictions_*.csv`: one row per text with gold label, predicted label, and prompt name
- `raw_predictions_*.jsonl`: the raw model response before parsing

```bash
ls -1 results/
```

The easiest way to regenerate the latest chart is:

Note: an accuracy plot is generated automatically into `results/accuracy_plot_latest.png` after running `src/runner.py`.

If you want to inspect the latest metrics directly:

```bash
python -c "import pandas as pd; from glob import glob; latest = sorted(glob('results/metrics_*.csv'))[-1]; print(pd.read_csv(latest).to_string(index=False))"
```

To inspect the latest predictions:

```bash
python -c "import pandas as pd; from glob import glob; latest = sorted(glob('results/predictions_*.csv'))[-1]; df = pd.read_csv(latest); print(df[['model','prompt','gold_label','predicted_label']].head())"
```

## What To Include In Report

Use `report/report_template.md` and fill:
- Problem statement
- Dataset and preprocessing
- Prompt strategies and model setup
- Results table and chart
- Analysis of what worked, failed, and why

For this project, the main story to report is:
- Few-shot prompting performed best overall.
- The base model was consistently stronger than the small model.
- CoT no longer failed after the prompt was fixed, but it was not the best strategy.
- Constraint-based output helped, but it was slightly less stable than few-shot.

## Notes
- Keep dataset small at first because local inference can still be slow on CPU.
- If a response cannot be parsed to a valid label, it is marked `unknown` and excluded from metric computation.
- The latest experiment in this workspace uses 200 SST-2 validation examples and stores the newest chart as `results/accuracy_plot_latest.png`.
 - The latest experiment in this workspace uses 200 SST-2 validation examples.
