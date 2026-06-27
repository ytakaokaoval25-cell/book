from typing import List
import pandas as pd


REQUIRED_BOOKS_MASTER = [
    "id", "series", "title", "author", "publication_year"
]
REQUIRED_BOOKS_CLASSIFIED = [
    "id", "title", "author", "series", "publication_year", "primary_field", "historical_phase", "confidence_1_5"
]
REQUIRED_EDGES = [
    "edge_id", "source_id", "target_id", "relation_type", "confidence_1_5"
]


def validate_required_columns(df: pd.DataFrame, required: List[str]) -> List[str]:
    missing = [c for c in required if c not in df.columns]
    return missing


def validate_unique_ids(df: pd.DataFrame, id_column: str) -> List[str]:
    duplicates = df[id_column][df[id_column].duplicated()].tolist()
    return duplicates


def validate_edge_references(edges_df: pd.DataFrame, master_df: pd.DataFrame) -> List[str]:
    ids = set(master_df["id"].astype(str).tolist())
    missing = []
    for _, row in edges_df.iterrows():
        if str(row.get("source_id")) not in ids:
            missing.append(f"source missing: {row.get('edge_id')} -> {row.get('source_id')}")
        if str(row.get("target_id")) not in ids:
            missing.append(f"target missing: {row.get('edge_id')} -> {row.get('target_id')}")
    return missing


def validate_confidence(df: pd.DataFrame, column: str) -> List[str]:
    invalid = []
    for _, row in df.iterrows():
        try:
            value = int(row.get(column, 0))
            if value < 1 or value > 5:
                invalid.append(f"invalid confidence {value} for id {row.get('id')}")
        except Exception:
            invalid.append(f"invalid confidence {row.get('id')}: {row.get(column)}")
    return invalid
