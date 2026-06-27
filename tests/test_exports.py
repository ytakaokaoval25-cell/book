import pandas as pd
from src.export_mermaid import build_mermaid
from src.export_matrix import build_matrix


def test_build_mermaid():
    master_df = pd.DataFrame([{"id":"1","title":"A"},{"id":"2","title":"B"}])
    edges_df = pd.DataFrame([{"source_id":"1","target_id":"2","relation_label":"influence"}])
    mermaid = build_mermaid(edges_df, master_df)
    assert "A" in mermaid and "B" in mermaid


def test_build_matrix():
    classified_df = pd.DataFrame([
        {"id":"1","primary_field":"哲学・人間論","historical_phase":"PHASE 1"},
        {"id":"2","primary_field":"科学・自然論","historical_phase":"PHASE 3"}
    ])
    matrix_df = build_matrix(classified_df)
    assert matrix_df.loc[0, "count"] == 1
