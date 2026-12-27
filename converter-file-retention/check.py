"""Value checks for converter-file-retention (validate.py runs them)."""
from datetime import date


def checks(rows):
    hours = {r["service"]: r["max_hours_kept"] for r in rows}
    return [
        (len(rows) == 14 and len(hours) == 14, f"14 different services ({len(rows)})"),
        (all(v == "" or (v.isdigit() and int(v) <= 168) for v in hours.values()), "hours are whole numbers, 0 to 168"),
        (all(r["note"] for r in rows if r["max_hours_kept"] in ("", "0")), "a row with no number, or with 0, has a note"),
        (all(r["source"].startswith("https://") for r in rows), "every row has an https source"),
        (all(date.fromisoformat(r["checked"]) for r in rows), "every row has the day it was read"),
    ]
