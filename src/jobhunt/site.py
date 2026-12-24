"""Build the web page for GitHub Pages into site/.  Run:  python -m jobhunt.site"""

import shutil
from pathlib import Path

import pandas as pd

from jobhunt.load import DATA, load

OUT = Path(__file__).resolve().parents[2] / "site"
TEMPLATE = Path(__file__).with_name("page.html")
# the page needs no company codes, so it does not get them
COLUMNS = ["channel", "role_group", "source_group", "applied_month", "invited", "reached_talk", "reached_round_2", "stop_reason"]


def render(df: pd.DataFrame) -> str:
    data = df[COLUMNS].to_json(orient="records").replace("</", "<\\/")
    return TEMPLATE.read_text(encoding="utf-8").replace("__TOTAL__", str(len(df))).replace("__DATA__", data)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "index.html").write_text(render(load()), encoding="utf-8")
    shutil.copy(DATA, OUT / "applications.csv")
    print(f"Page written to {OUT / 'index.html'}")
