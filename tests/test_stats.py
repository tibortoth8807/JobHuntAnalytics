import pandas as pd
import pytest

from jobhunt.stats import compare, rate_by, wilson


def test_wilson_matches_a_known_value():
    low, high = wilson(10, 100)
    assert low == pytest.approx(0.0552, abs=1e-3)
    assert high == pytest.approx(0.1744, abs=1e-3)


def test_wilson_does_not_claim_certainty_for_zero_successes():
    low, high = wilson(0, 28)
    assert low == 0
    assert 0.10 < high < 0.15


def test_wilson_without_data_says_nothing():
    assert wilson(0, 0) == (0.0, 1.0)


def test_rate_by_counts_each_group():
    df = pd.DataFrame({"g": ["a", "a", "b"], "reached_talk": [True, False, False]})
    table = rate_by(df, "g")
    assert table.loc["a", "rate"] == 0.5
    assert table.loc["b", "talks"] == 0


def test_compare_finds_no_difference_in_equal_groups():
    df = pd.DataFrame({"reached_talk": [True, False] * 10})
    result = compare(df, pd.Series([True] * 10 + [False] * 10))
    assert result["p_value"] == pytest.approx(1.0)
