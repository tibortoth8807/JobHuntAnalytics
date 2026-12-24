import json
import re

from jobhunt.load import load
from jobhunt.site import COLUMNS, render


def test_page_holds_every_application_and_only_the_chosen_columns():
    page = render(load())
    rows = json.loads(re.search(r'type="application/json">(.*?)</script>', page, re.S).group(1))
    assert len(rows) == len(load())
    assert set(rows[0]) == set(COLUMNS)
    assert "company_id" not in rows[0]
    assert "__DATA__" not in page and "__TOTAL__" not in page
