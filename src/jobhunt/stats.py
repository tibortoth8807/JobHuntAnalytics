"""Rates with honest error bars, and one test."""

import math

import pandas as pd
from scipy.stats import fisher_exact


def wilson(successes: int, total: int, z: float = 1.96) -> tuple[float, float]:
    """95% Wilson interval for a proportion.

    The usual p +/- 1.96*SE interval breaks on small samples: for 0 of 28 it says
    "exactly 0%". Wilson stays sensible there.
    """
    if total == 0:
        return (0.0, 1.0)
    p = successes / total
    centre = p + z**2 / (2 * total)
    spread = z * math.sqrt(p * (1 - p) / total + z**2 / (4 * total**2))
    scale = 1 + z**2 / total
    return (max(0.0, (centre - spread) / scale), min(1.0, (centre + spread) / scale))


def rate_by(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Share of applications that led to a talk, per group, with its interval."""
    table = df.groupby(column)["reached_talk"].agg(talks="sum", applications="count")
    table["rate"] = table["talks"] / table["applications"]
    bounds = [wilson(int(t), int(n)) for t, n in zip(table["talks"], table["applications"])]
    table["low"], table["high"] = zip(*bounds)
    return table.sort_values("rate", ascending=False)


def compare(df: pd.DataFrame, in_group: pd.Series) -> dict[str, float]:
    """Fisher's exact test: does this group get talks more often than the rest?"""
    a, b = df[in_group]["reached_talk"], df[~in_group]["reached_talk"]
    table = [[a.sum(), (~a).sum()], [b.sum(), (~b).sum()]]
    result = fisher_exact(table)
    return {
        "group_rate": a.mean(),
        "rest_rate": b.mean(),
        "odds_ratio": float(result[0]),
        "p_value": float(result[1]),
    }
