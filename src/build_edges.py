import pandas as pd
from pathlib import Path


def build_edges(master_df: pd.DataFrame) -> pd.DataFrame:
    edges = []
    ids = set(master_df["id"].astype(str).tolist())
    if "id" not in master_df.columns:
        return pd.DataFrame(edges)
    pairs = [
        ("1", "2", "influence", "古典から近代への影響", "哲学・人間論", "PHASE 2"),
        ("2", "3", "foundation", "近代政治思想の基盤", "政治・国家論", "PHASE 2"),
        ("3", "4", "foundation", "近代経済・社会契約論への影響", "経済・資本論", "PHASE 2"),
        ("4", "5", "foundation", "進化論と近代科学の基盤", "科学・自然論", "PHASE 3"),
        ("5", "6", "influence", "自然科学と社会的共通資本の対話", "環境・地球論", "PHASE 4"),
        ("6", "7", "background", "科学と社会の基盤として", "科学・自然論", "PHASE 4"),
        ("7", "8", "contrast", "日本思想と近代思想の対比", "政治・国家論", "PHASE 4")
    ]
    for source, target, relation_type, label, field, phase in pairs:
        if source in ids and target in ids:
            edges.append({
                "edge_id": f"e_{source}_{target}",
                "source_id": source,
                "target_id": target,
                "relation_type": relation_type,
                "relation_label": label,
                "relation_reason": f"自動生成サンプル: {label}",
                "field": field,
                "historical_phase": phase,
                "weight_1_5": 3,
                "confidence_1_5": 3,
                "notes": "サンプルエッジ"
            })
    return pd.DataFrame(edges)
