"""Value checks for hidden-data-after-conversion (validate.py runs them)."""
from datetime import date


def checks(rows):
    keys = [(r["test"], r["tool"], r["operation"], r["hidden_item"]) for r in rows]
    return [
        (len(rows) == 111 and len(set(keys)) == 111, f"111 different results ({len(rows)})"),
        (all(r["left"] in ("yes", "no") for r in rows), "left is yes or no"),
        (len({r["test"] for r in rows}) == 10, "10 tests"),
        (all(r["page"].startswith("https://") for r in rows), "every row has an https page"),
        (all(date.fromisoformat(r["tested"]) for r in rows), "every row has the day of the test"),
    ]
