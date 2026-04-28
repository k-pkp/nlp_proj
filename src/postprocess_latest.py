from pathlib import Path

from plot_results import plot_accuracy_by_prompt


def main() -> None:
    results_dir = Path("results")
    metric_files = sorted(results_dir.glob("metrics_*.csv"))

    if not metric_files:
        raise FileNotFoundError("No metrics_*.csv found in results/. Run src/runner.py first.")

    latest_metrics = metric_files[-1]
    output_plot = results_dir / "accuracy_plot_latest.png"

    plot_accuracy_by_prompt(latest_metrics, output_plot)

    print("Post-processing complete:")
    print(f"- latest metrics: {latest_metrics}")
    print(f"- accuracy plot: {output_plot}")


if __name__ == "__main__":
    main()
