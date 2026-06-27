import re
from pathlib import Path
from typing import Dict, List, Tuple
import pandas as pd
from .normalize import load_yaml


def _match_keywords(text: str, keywords: List[str]) -> bool:
    normalized = text.lower()
    return any(k.lower() in normalized for k in keywords)


def classify_field(row, taxonomy):
    text = " ".join(str(row.get(c, "")) for c in ["title", "subtitle", "catalog_genre", "description"])
    text = text.replace("_", " ")
    scores = []
    for field, spec in taxonomy.get("fields", {}).items():
        if _match_keywords(text, spec.get("keywords", [])):
            scores.append(field)
    if not scores:
        return None, None, None, "unknown", 2
    primary = scores[0]
    secondary = scores[1] if len(scores) > 1 else None
    cross = ", ".join(scores[1:]) if len(scores) > 1 else None
    return primary, secondary, cross, f"matched {', '.join(scores)}", 3


def classify_phase(row, phases):
    text = " ".join(str(row.get(c, "")) for c in ["title", "subtitle", "description", "catalog_genre"])
    for phase, spec in phases.get("phases", {}).items():
        if _match_keywords(text, spec.get("keywords", [])):
            return phase, None, 3
    return "unknown", None, 2


def classify_priority(row, priority_rules):
    text = " ".join(str(row.get(c, "")) for c in ["title", "subtitle", "description", "catalog_genre"])
    for level, spec in priority_rules.get("priority", {}).items():
        if _match_keywords(text, spec.get("keywords", [])):
            return level, f"matched {level} priority keywords", 3
    return "C", "default fallback for background/事例", 2


def classify_books(master_df: pd.DataFrame, taxonomy_path: str, phases_path: str, priority_path: str) -> pd.DataFrame:
    taxonomy = load_yaml(taxonomy_path)
    phases = load_yaml(phases_path)
    priority_rules = load_yaml(priority_path)
    classified = []
    for _, row in master_df.iterrows():
        primary_field, secondary_field, cross_field, field_reason, field_confidence = classify_field(row, taxonomy)
        historical_phase, era_reason, phase_confidence = classify_phase(row, phases)
        reading_priority, priority_reason, priority_confidence = classify_priority(row, priority_rules)
        classified.append({
            "id": row.get("id", ""),
            "title": row.get("title", ""),
            "author": row.get("author", ""),
            "series": row.get("series", ""),
            "edition": row.get("edition", ""),
            "publication_year": row.get("publication_year", ""),
            "primary_field": primary_field,
            "secondary_field": secondary_field,
            "cross_field": cross_field,
            "field_reason": field_reason,
            "historical_phase": historical_phase,
            "topic_start_year": "",
            "topic_end_year": "",
            "era_reason": era_reason,
            "paradigm_cluster": "",
            "confidence_1_5": field_confidence if primary_field else phase_confidence,
            "notes": "仮分類" if primary_field is None or historical_phase == "unknown" else ""
        })
    return pd.DataFrame(classified)


def build_interpretations(master_df: pd.DataFrame) -> pd.DataFrame:
    interpretations = []
    defaults = {
        "core_question": "",
        "historical_background": "",
        "author_core_concern": "",
        "why_needed": "",
        "paradigm_before": "",
        "paradigm_shift": "",
        "paradigm_after": "",
        "influence_keywords": "",
        "influenced_by": "",
        "influenced": "",
        "reading_role": "",
        "reading_priority": "",
        "priority_reason": "",
        "difficulty_1_5": "",
        "recommended_before": "",
        "recommended_after": "",
        "confidence_1_5": "",
        "notes": ""
    }
    for _, row in master_df.iterrows():
        interpretations.append({"id": row.get("id", ""), "title": row.get("title", ""), **defaults})
    return pd.DataFrame(interpretations)
