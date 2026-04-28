from pathlib import Path
from typing import Optional

import pandas as pd
from datasets import load_dataset


def prepare_sst2_subset(
    output_csv_path: Path,
    sample_size: int = 200,
    seed: int = 42,
    split: str = "validation",
) -> pd.DataFrame:
    dataset = load_dataset("glue", "sst2", split=split)

    df = pd.DataFrame(dataset)
    df = df[["sentence", "label"]].rename(columns={"sentence": "text"})

    if sample_size < len(df):
        df = df.sample(n=sample_size, random_state=seed).reset_index(drop=True)
    else:
        df = df.reset_index(drop=True)

    output_csv_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv_path, index=False)
    return df


def load_or_prepare_dataset(
    dataset_csv_path: Path,
    sample_size: int,
    seed: int,
    force_refresh: bool = False,
) -> pd.DataFrame:
    if dataset_csv_path.exists() and not force_refresh:
        return pd.read_csv(dataset_csv_path)

    return prepare_sst2_subset(
        output_csv_path=dataset_csv_path,
        sample_size=sample_size,
        seed=seed,
    )


def label_id_to_name(label_id: int) -> str:
    return "positive" if int(label_id) == 1 else "negative"
