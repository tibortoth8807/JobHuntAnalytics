"""Load and check the published data."""

from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data" / "applications.csv"


def load(path: Path | str = DATA) -> pd.DataFrame:
    df = pd.read_csv(path)
    check(df)
    return df


def check(df: pd.DataFrame) -> None:
    """Stop on data that contradicts itself."""
    if not df["application_id"].is_unique:
        raise ValueError("application_id must be unique")
    if (df["reached_talk"] & ~df["invited"]).any():
        raise ValueError("a talk without an invitation")
    if (df["reached_round_2"] & ~df["reached_talk"]).any():
        raise ValueError("round 2 without a first talk")
    if (df["first_talk_month"].notna() != df["reached_talk"]).any():
        raise ValueError("first_talk_month must be set exactly when reached_talk is true")
    if (df["stop_reason"].notna() & ~df["reached_talk"]).any():
        raise ValueError("stop_reason is only recorded after a talk")
