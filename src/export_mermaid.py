from pathlib import Path
import pandas as pd


def build_mermaid(edges_df: pd.DataFrame, master_df: pd.DataFrame) -> str:
    title_map = {row["id"]: f"{row['title']}" for _, row in master_df.iterrows()}
    lines = ["flowchart LR"]
    for _, row in edges_df.iterrows():
        src = row["source_id"]
        tgt = row["target_id"]
        label = row.get("relation_label") or row.get("relation_type")
        src_label = title_map.get(src, src).replace("\n", " ")
        tgt_label = title_map.get(tgt, tgt).replace("\n", " ")
        lines.append(f"    {src}[\"{src_label}\"] -->|{label}| {tgt}[\"{tgt_label}\"]")
    return "\n".join(lines)


def export_mermaid(edges_df: pd.DataFrame, master_df: pd.DataFrame, output_path: str):
    mermaid = build_mermaid(edges_df, master_df)
    Path(output_path).write_text(mermaid, encoding="utf-8")
