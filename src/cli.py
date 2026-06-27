import argparse
from pathlib import Path
import pandas as pd
from .io_utils import read_csv, write_csv
from .normalize import normalize_master
from .classify import classify_books, build_interpretations
from .build_edges import build_edges
from .export_mermaid import export_mermaid
from .export_matrix import build_matrix, export_html
from .validate_data import (
    validate_required_columns,
    validate_unique_ids,
    validate_edge_references,
    validate_confidence,
)

BASE = Path(__file__).resolve().parents[1]

REQUIRED_BOOKS_MASTER = [
    "id", "series", "title", "author", "publication_year"
]
REQUIRED_BOOKS_CLASSIFIED = [
    "id", "title", "author", "series", "publication_year", "primary_field", "historical_phase", "confidence_1_5"
]
REQUIRED_EDGES = [
    "edge_id", "source_id", "target_id", "relation_type", "confidence_1_5"
]


def init_sample():
    raw_path = BASE / "data" / "raw" / "iwanami_shinsho_raw_sample.csv"
    master_path = BASE / "data" / "processed" / "books_master.csv"
    classified_path = BASE / "data" / "processed" / "books_classified.csv"
    interpretations_path = BASE / "data" / "processed" / "book_interpretations.csv"
    edges_path = BASE / "data" / "processed" / "paradigm_edges.csv"
    export_nodes = BASE / "data" / "exports" / "paradigm_network_nodes.csv"
    export_edges = BASE / "data" / "exports" / "paradigm_network_edges.csv"

    if not raw_path.exists():
        raise FileNotFoundError(f"Sample raw CSV not found: {raw_path}")
    raw_df = read_csv(raw_path)
    master_df = normalize_master(raw_df)
    write_csv(master_df, master_path)
    classified_df = classify_books(master_df, BASE / "config" / "taxonomy.yml", BASE / "config" / "phases.yml", BASE / "config" / "priority_rules.yml")
    write_csv(classified_df, classified_path)
    interpretations_df = build_interpretations(master_df)
    write_csv(interpretations_df, interpretations_path)
    edges_df = build_edges(master_df)
    write_csv(edges_df, edges_path)
    nodes_df = master_df[["id", "title", "author", "series", "publication_year"]].copy()
    write_csv(nodes_df, export_nodes)
    write_csv(edges_df, export_edges)
    reading_roadmap = master_df[["id", "title", "author", "series", "publication_year"]].copy()
    reading_roadmap["reading_order"] = range(1, len(reading_roadmap) + 1)
    reading_roadmap.to_csv(BASE / "data" / "exports" / "reading_roadmap.csv", index=False, encoding="utf-8-sig")
    print("init-sample completed")


def classify():
    master_path = BASE / "data" / "processed" / "books_master.csv"
    classified_path = BASE / "data" / "processed" / "books_classified.csv"
    master_df = normalize_master(read_csv(master_path))
    classified_df = classify_books(master_df, BASE / "config" / "taxonomy.yml", BASE / "config" / "phases.yml", BASE / "config" / "priority_rules.yml")
    write_csv(classified_df, classified_path)
    print("classify completed")


def build_edges_cmd():
    master_path = BASE / "data" / "processed" / "books_master.csv"
    edges_path = BASE / "data" / "processed" / "paradigm_edges.csv"
    export_edges = BASE / "data" / "exports" / "paradigm_network_edges.csv"
    master_df = normalize_master(read_csv(master_path))
    edges_df = build_edges(master_df)
    write_csv(edges_df, edges_path)
    write_csv(edges_df, export_edges)
    print("build-edges completed")


def export_mermaid_cmd():
    master_df = normalize_master(read_csv(BASE / "data" / "processed" / "books_master.csv"))
    edges_df = read_csv(BASE / "data" / "processed" / "paradigm_edges.csv")
    export_mermaid(edges_df, master_df, BASE / "outputs" / "mermaid" / "sample_paradigm_map.mmd")
    print("export-mermaid completed")


def export_matrix_cmd():
    classified_df = read_csv(BASE / "data" / "processed" / "books_classified.csv")
    matrix_df = build_matrix(classified_df)
    write_csv(matrix_df, BASE / "data" / "exports" / "field_phase_matrix.csv")
    export_html(matrix_df, BASE / "outputs" / "html" / "timeline_matrix.html")
    print("export-matrix completed")


def validate_cmd():
    master_df = read_csv(BASE / "data" / "processed" / "books_master.csv")
    classified_df = read_csv(BASE / "data" / "processed" / "books_classified.csv")
    edges_df = read_csv(BASE / "data" / "processed" / "paradigm_edges.csv")
    errors = []
    errors.extend(validate_required_columns(master_df, REQUIRED_BOOKS_MASTER))
    errors.extend(validate_required_columns(classified_df, REQUIRED_BOOKS_CLASSIFIED))
    errors.extend(validate_required_columns(edges_df, REQUIRED_EDGES))
    errors.extend(validate_unique_ids(master_df, "id"))
    errors.extend(validate_unique_ids(classified_df, "id"))
    errors.extend(validate_unique_ids(edges_df, "edge_id"))
    errors.extend(validate_edge_references(edges_df, master_df))
    errors.extend(validate_confidence(classified_df, "confidence_1_5"))
    errors.extend(validate_confidence(edges_df, "confidence_1_5"))
    if errors:
        print("Validation errors found:")
        for err in errors:
            print(" -", err)
        raise SystemExit(1)
    print("validate completed")


def all_cmd():
    init_sample()
    classify()
    build_edges_cmd()
    export_mermaid_cmd()
    export_matrix_cmd()
    validate_cmd()
    print("all completed")


def main():
    parser = argparse.ArgumentParser(description="iwanami paradigm map CLI")
    parser.add_argument("command", choices=["init-sample", "classify", "build-edges", "export-mermaid", "export-matrix", "validate", "all"])
    args = parser.parse_args()
    if args.command == "init-sample":
        init_sample()
    elif args.command == "classify":
        classify()
    elif args.command == "build-edges":
        build_edges_cmd()
    elif args.command == "export-mermaid":
        export_mermaid_cmd()
    elif args.command == "export-matrix":
        export_matrix_cmd()
    elif args.command == "validate":
        validate_cmd()
    elif args.command == "all":
        all_cmd()

if __name__ == "__main__":
    main()
