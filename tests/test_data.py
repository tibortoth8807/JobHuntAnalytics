import pytest

from jobhunt.export import star_schema
from jobhunt.load import check, load

ALLOWED = {
    "application_id", "company_id", "channel", "role_group", "source_group", "applied_month",
    "status", "invited", "reached_talk", "reached_round_2", "first_talk_month", "stop_reason",
}


def test_only_safe_columns_are_published():
    assert set(load().columns) == ALLOWED


def test_company_ids_are_codes():
    assert load()["company_id"].str.fullmatch(r"C\d{3}").all()


def test_check_catches_a_contradiction():
    df = load()
    df.loc[df.index[~df["reached_talk"]][0], "reached_round_2"] = True
    with pytest.raises(ValueError, match="round 2"):
        check(df)


def test_star_schema_keeps_every_application():
    df = load()
    tables = star_schema(df)
    fact = tables["fact_application"]
    assert len(fact) == len(df)
    merged = fact.merge(tables["dim_role"], on="role_key")
    assert merged["role_group"].value_counts().to_dict() == df["role_group"].value_counts().to_dict()
