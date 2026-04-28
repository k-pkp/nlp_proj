import textwrap
from pathlib import Path
import pandas as pd
from sklearn.metrics import confusion_matrix


def latest_file(dirpath: Path, pattern: str) -> Path:
    files = sorted(dirpath.glob(pattern))
    if not files:
        raise FileNotFoundError(f"No files match {pattern} in {dirpath}")
    return files[-1]


def render_metrics_table(metrics_df: pd.DataFrame) -> str:
    lines = []
    lines.append("| Model | Prompt | n | Accuracy | Precision | Recall | F1 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|")
    for _, r in metrics_df.iterrows():
        lines.append(
            f"| {r['model']} | {r['prompt']} | {int(r['n_samples'])} | {r['accuracy']:.3f} | {r['precision']:.3f} | {r['recall']:.3f} | {r['f1']:.3f} |"
        )
    return "\n".join(lines)


def build_final_report(out_path: Path, metrics_csv: Path, plot_path: Path) -> None:
    metrics_df = pd.read_csv(metrics_csv)

    header = "# Final Report — Prompt Engineering on SST-2\n"
    intro = textwrap.dedent(
        """
        This report summarizes the experiment comparing four prompt strategies across two FLAN-T5 models
        on a 200-example subset of SST-2. The experiment saves raw responses, parsed predictions, and
        aggregated metrics. An accuracy plot is included below.
        """
    )

    with out_path.open("w", encoding="utf-8") as fp:
        fp.write(header + "\n")
        fp.write(intro + "\n")
        fp.write("## Metrics\n\n")
        fp.write(render_metrics_table(metrics_df) + "\n\n")
        if plot_path.exists():
            fp.write(f"![accuracy plot]({plot_path})\n\n")
        fp.write("## Key Findings\n\n")
        fp.write("- Few-shot prompting performed best overall.\n")
        fp.write("- The base model outperforms the small model across prompts.\n")
        fp.write("- CoT became usable after prompt revision but was not the top strategy.\n")


def build_error_analysis(out_path: Path, predictions_csv: Path) -> None:
    df = pd.read_csv(predictions_csv)
    df['is_error'] = df['predicted_label'] != df['gold_label']

    total = len(df)
    errors = df['is_error'].sum()

    lines = []
    lines.append("# Error Analysis\n")
    lines.append(f"- Total examples: {total}")
    lines.append(f"- Total misclassifications: {errors} ({errors/total:.2%})\n")

    # Overall confusion matrix
    gold = df['gold_label'].fillna('unknown')
    pred = df['predicted_label'].fillna('unknown')
    labels = ['positive', 'negative']
    cm = confusion_matrix(gold, pred, labels=labels)
    lines.append("## Confusion Matrix (overall)\n")
    lines.append("| | predicted: positive | predicted: negative |")
    lines.append("|---:|---:|---:|")
    lines.append(f"| gold: positive | {cm[0,0]} | {cm[0,1]} |")
    lines.append(f"| gold: negative | {cm[1,0]} | {cm[1,1]} |\n")

    # Per model/prompt confusion and top errors
    grouped = df.groupby(['model','prompt'])
    for (model,prompt), g in grouped:
        g_gold = g['gold_label'].fillna('unknown')
        g_pred = g['predicted_label'].fillna('unknown')
        g_cm = confusion_matrix(g_gold, g_pred, labels=labels)
        lines.append(f"### {model} — {prompt}\n")
        lines.append(f"| | pred:+ | pred:- |")
        lines.append(f"|---:|---:|---:|")
        lines.append(f"| gold:+ | {g_cm[0,0]} | {g_cm[0,1]} |")
        lines.append(f"| gold:- | {g_cm[1,0]} | {g_cm[1,1]} |\n")

        # top 5 misclassified examples for this group
        mis = g[g['predicted_label'] != g['gold_label']].head(5)
        if not mis.empty:
            lines.append("Top misclassifications:\n")
            for _, r in mis.iterrows():
                text = r['text'].replace('\n',' ')[:300]
                lines.append(f"- gold={r['gold_label']} predicted={r['predicted_label']} — {text}")
                raw = str(r.get('raw_response',''))[:500].replace('\n',' ')
                lines.append(f"  - raw: {raw}")
            lines.append("\n")

    with out_path.open("w", encoding="utf-8") as fp:
        fp.write("\n".join(lines))


def main():
    root = Path.cwd()
    results = root / "results"
    report_dir = root / "report"
    report_dir.mkdir(exist_ok=True)

    metrics_csv = latest_file(results, "metrics_*.csv")
    predictions_csv = latest_file(results, "predictions_*.csv")
    plot_path = results / "accuracy_plot_latest.png"

    build_final_report(report_dir / "final_report.md", metrics_csv, plot_path)
    build_error_analysis(report_dir / "error_analysis.md", predictions_csv)

    print("Reports generated:")
    print(f"- {report_dir / 'final_report.md'}")
    print(f"- {report_dir / 'error_analysis.md'}")


if __name__ == '__main__':
    main()
