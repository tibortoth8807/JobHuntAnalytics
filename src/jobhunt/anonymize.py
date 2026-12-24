"""Turn the private tracker (Excel) into a CSV that is safe to publish.

Usage:  python -m jobhunt.anonymize data/raw/tracker.xlsx data/applications.csv

What is removed: company names, job titles, contacts, notes, salaries, exact dates.
What stays: role group, source group, channel, outcome, month.
"""

import random
import sys
from pathlib import Path

import pandas as pd

ROLE = {
    "Ipari / beágyazott / CAD": "industrial_embedded",
    ".NET / full-stack": "dotnet_fullstack",
    "DevOps / cloud / üzemeltetés": "devops_cloud_ops",
    "Tesztelés": "testing",
    "Egyéb szoftverfejlesztés": "other_software",
    "Nem IT": "non_it",
    "Adat / AI": "data_ai",
    "Low-code / vállalati platform": "low_code_platform",
    "Elemzés / vezetés / egyéb IT": "analysis_management",
}
SOURCE = {
    "Fejvadász / megkeresés": "recruiter",
    "LinkedIn": "linkedin",
    "Céges karrieroldal": "company_site",
    "Állásportál": "job_board",
    "Ajánlás / ismerős": "referral",
    "Állásbörze": "job_fair",
    "Nincs feljegyezve": "unknown",
    "DT belső": "internal",
    "DT külsősként": "former_employer_external",
}
STATUS = {
    "Elutasítva": "rejected",
    "Élő vagy friss": "open",
    "Nincs válasz 30+ napja": "no_reply",
    "Más okból lezárult": "closed_other",
}
REASON = {
    "Hiányzó konkrét tapasztalat": "missing_experience",
    "Indok nélkül elutasítva": "no_reason_given",
    "Nem jelentkeztek többet": "ghosted",
    "Élő kód vagy elméleti teszt": "coding_or_theory_test",
    "Te léptél ki / nem illett": "withdrew_or_no_fit",
    "Üzleti ok a cégnél": "business_reason",
    "Német nyelv": "language",
}
FIRST_TALK = {
    "2026. júl–aug": "2026-08",  # exact month unknown: July or August
    "2026. szept": "2026-09",
    "2026. okt": "2026-10",
    "2026. nov": "2026-11",
    "2026. dec": "2026-12",
}


def _translate(series: pd.Series, mapping: dict[str, str]) -> pd.Series:
    """Map labels and fail loudly on one we do not know."""
    unknown = set(series.dropna()) - set(mapping)
    if unknown:
        raise ValueError(f"Unknown {series.name} labels: {sorted(unknown)}")
    return series.map(mapping)


def anonymize(raw: pd.DataFrame) -> pd.DataFrame:
    raw = raw[raw["Beleszámít"] == "igen"].reset_index(drop=True)

    # Random codes: the same company keeps one code, but the code says nothing about it.
    companies = sorted(raw["Cég"].fillna("?").unique())
    random.SystemRandom().shuffle(companies)
    code = {name: f"C{i:03d}" for i, name in enumerate(companies, start=1)}

    out = pd.DataFrame(
        {
            "company_id": raw["Cég"].fillna("?").map(code),
            "channel": raw["DT / külső"].map({"DT": "former_employer", "Külső": "external"}),
            "role_group": _translate(raw["Szerepkör"], ROLE),
            "source_group": _translate(raw["Forráscsoport"], SOURCE),
            "applied_month": pd.to_datetime(raw["Beadva"]).dt.strftime("%Y-%m"),
            "status": _translate(raw["Állapot"], STATUS),
            "invited": raw["Behívás"].eq("igen"),
            "reached_talk": raw["Beszélgetésig jutott"].eq("igen"),
            "reached_round_2": raw["2. forduló"].eq("igen"),
            "first_talk_month": _translate(raw["Első beszélgetés"], FIRST_TALK),
            "stop_reason": _translate(raw["Elakadás oka"], REASON),
        }
    )
    # Shuffle, so that the row order does not give the timeline away.
    out = out.sample(frac=1).reset_index(drop=True)
    out.insert(0, "application_id", range(1, len(out) + 1))
    return out


if __name__ == "__main__":
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    result = anonymize(pd.read_excel(source, sheet_name="Adatok"))
    result.to_csv(target, index=False)
    print(f"{len(result)} rows written to {target}")
