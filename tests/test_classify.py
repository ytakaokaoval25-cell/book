import pandas as pd
from src.classify import classify_books
from pathlib import Path

def test_classify_books():
    data = [{
        "id": "1",
        "series": "岩波新書",
        "title": "哲学入門",
        "subtitle": "",
        "author": "",
        "catalog_genre": "哲学",
        "description": "人間と倫理について",
        "publication_year": "2020"
    }]
    master_df = pd.DataFrame(data)
    result = classify_books(master_df, Path("config/taxonomy.yml"), Path("config/phases.yml"), Path("config/priority_rules.yml"))
    assert result.loc[0, "primary_field"] == "哲学・人間論"
    assert result.loc[0, "historical_phase"] == "unknown"

