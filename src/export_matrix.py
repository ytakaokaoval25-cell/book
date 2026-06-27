from pathlib import Path
import pandas as pd


def build_matrix(classified_df: pd.DataFrame) -> pd.DataFrame:
    matrix = classified_df.copy()
    matrix["historical_phase"] = matrix["historical_phase"].fillna("unknown")
    matrix["primary_field"] = matrix["primary_field"].fillna("unknown")
    pivot = (
        matrix.groupby(["primary_field", "historical_phase"]).size().reset_index(name="count")
    )
    return pivot


def export_html(matrix_df: pd.DataFrame, output_path: str):
    html = matrix_df.to_html(index=False, justify="center")
    Path(output_path).write_text(html, encoding="utf-8")
