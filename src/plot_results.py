from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def plot_accuracy_by_prompt(metrics_csv_path: Path, output_png_path: Path) -> None:
    df = pd.read_csv(metrics_csv_path)

    if df.empty:
        raise ValueError("Metrics table is empty. Run experiments first.")

    plt.figure(figsize=(10, 6))
    sns.barplot(data=df, x="prompt", y="accuracy", hue="model")
    plt.xticks(rotation=25, ha="right")
    plt.ylim(0, 1)
    plt.title("Accuracy by Prompt Strategy and Model")
    plt.tight_layout()

    output_png_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(output_png_path, dpi=200)
    plt.close()
