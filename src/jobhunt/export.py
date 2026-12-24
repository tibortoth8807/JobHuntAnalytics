"""Build the star schema for Power BI and a SQLite file.  Run:  python -m jobhunt.export"""

import sqlite3
from pathlib import Path

import pandas as pd

from jobhunt.load import load

ROOT = Path(__file__).resolve().parents[2]
DIMENSIONS = {"dim_role": "role_group", "dim_source": "source_group", "dim_status": "status"}


def star_schema(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    fact = df.copy()
    tables: dict[str, pd.DataFrame] = {}
    for name, column in DIMENSIONS.items():
        values = sorted(fact[column].unique())
        key = name.replace("dim_", "") + "_key"
        tables[name] = pd.DataFrame({key: range(1, len(values) + 1), column: values})
        fact[key] = fact[column].map(dict(zip(values, tables[name][key])))
        fact = fact.drop(columns=column)
    flags = ["invited", "reached_talk", "reached_round_2"]
    fact[flags] = fact[flags].astype(int)
    tables["fact_application"] = fact
    return tables


if __name__ == "__main__":
    tables = star_schema(load())
    with sqlite3.connect(ROOT / "data" / "jobhunt.db") as db:
        for name, table in tables.items():
            table.to_csv(ROOT / "powerbi" / "data" / f"{name}.csv", index=False)
            table.to_sql(name, db, index=False, if_exists="replace")
    print("Star schema written to powerbi/data and data/jobhunt.db")
