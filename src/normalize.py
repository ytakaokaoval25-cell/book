import yaml
from pathlib import Path
from typing import Dict


def load_yaml(path: str) -> Dict:
    with Path(path).open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def normalize_text(value: str) -> str:
    if value is None:
        return ""
    return str(value).strip()


def normalize_master(df):
    df = df.copy()
    df.columns = [c.strip() for c in df.columns]
    for col in df.columns:
        df[col] = df[col].fillna("").astype(str).apply(normalize_text)
    return df
