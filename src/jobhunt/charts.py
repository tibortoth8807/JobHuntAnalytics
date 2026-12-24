"""The charts of the README. Run:  python -m jobhunt.charts"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from jobhunt.load import load
from jobhunt.stats import rate_by

OUT = Path(__file__).resolve().parents[2] / "docs" / "charts"
BLUE, GREY = "#2a78d6", "#bfbfb4"


def _clean(ax: plt.Axes) -> None:
    ax.spines[["top", "right"]].set_visible(False)


def rate_chart(df: pd.DataFrame, column: str, title: str) -> plt.Figure:
    table = rate_by(df, column).iloc[::-1]
    fig, ax = plt.subplots(figsize=(8, 0.5 * len(table) + 1.6))
    y = range(len(table))
    ax.hlines(y, table["low"] * 100, table["high"] * 100, color=GREY, linewidth=6)
    ax.plot(table["rate"] * 100, y, "o", color=BLUE, markersize=9)
    labels = [
        f"{str(name).replace('_', ' ')}  ({row.talks}/{row.applications})"
        for name, row in zip(table.index, table.itertuples())
    ]
    ax.set_yticks(list(y), labels)
    ax.set_xlim(left=-1)
    ax.set_xlabel("Applications that led to a talk, % (bar: 95% interval)")
    ax.set_title(title, loc="left", fontweight="bold")
    _clean(ax)
    fig.tight_layout()
    return fig


def monthly_chart(df: pd.DataFrame) -> plt.Figure:
    table = df.dropna(subset=["first_talk_month"]).pivot_table(
        index="first_talk_month", columns="channel", values="application_id", aggfunc="count", fill_value=0
    )
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(table.index, table["external"], color=BLUE, label="external companies")
    ax.bar(table.index, table["former_employer"], bottom=table["external"], color=GREY, label="former employer")
    ax.set_ylabel("Processes with a first talk")
    ax.set_title("When the internal channel closed, external talks took over", loc="left", fontweight="bold")
    ax.legend(frameon=False)
    _clean(ax)
    fig.tight_layout()
    return fig


if __name__ == "__main__":
    data = load()
    external = data[data["channel"] == "external"]
    OUT.mkdir(parents=True, exist_ok=True)
    rate_chart(external, "role_group", "Talks come from the roles closest to my experience").savefig(OUT / "roles.png", dpi=150)
    rate_chart(external, "source_group", "Recruiters convert best, on a small sample").savefig(OUT / "sources.png", dpi=150)
    monthly_chart(data).savefig(OUT / "monthly.png", dpi=150)
    print(f"Charts written to {OUT}")
