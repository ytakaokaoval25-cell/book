import pandas as pd

UTF8_BOM = "utf-8-sig"


def read_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path, dtype=str).fillna("")


def write_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False, encoding=UTF8_BOM)
