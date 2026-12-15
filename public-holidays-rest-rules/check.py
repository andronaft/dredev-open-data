"""Value checks for public-holidays-rest-rules (validate.py runs them). The holiday table is read from
data/public-holidays.csv next to this file; Easter-based and weekday-based dates are recomputed."""
import csv
import os
import re
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
UK = ("england-and-wales", "scotland", "northern-ireland")


def _easter(y):
    a, b, c = y % 19, y // 100, y % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    return date(y, (h + l_ - 7 * m + 114) // 31, (h + l_ - 7 * m + 114) % 31 + 1)


def _holidays():
    with open(os.path.join(HERE, "data", "public-holidays.csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def checks(rows):
    out = []
    hs = _holidays()
    out.append((len(rows) == 14 and len({r["region"] for r in rows}) == 14, f"14 regions ({len(rows)})"))
    rest = {r["region"]: r["min_daily_rest_hours"] for r in rows}
    out.append((rest["spain"] == "12" and all(rest[k] == "" for k in ("mexico", "united-states", "ukraine"))
                and all(v == "11" for k, v in rest.items() if k not in ("spain", "mexico", "united-states", "ukraine")),
                "daily rest: 12 h in Spain, 11 h in the other 10, no fixed hours in Mexico, the US and Ukraine"))
    out.append((all(r["rest_law"] and r["rest_law_url"].startswith("https://") for r in rows), "every rest rule names its statute with an https link"))
    bad = [h["date"] for h in hs if f"{date.fromisoformat(h['date']):%A}" != h["weekday"]]
    out.append((not bad, f"{len(hs)} holidays: weekday matches the date" + (f": {bad[:5]}" if bad else "")))
    out.append((len({(h["region"], h["date"]) for h in hs}) == len(hs), "no region has the same date twice"))
    by = {}
    for h in hs:
        by.setdefault(h["region"], []).append(h)
    bad = []
    for r in rows:
        mine = [h for h in by.get(r["region"], []) if h["date"].startswith("2027-")]
        listed = "; ".join(f"{h['date']} {h['name']}" for h in mine)
        years = sorted({int(h["date"][:4]) for h in by.get(r["region"], [])})
        if int(r["holidays_in_2027"]) != len(mine) or r["holidays_2027"] != listed or r["holiday_years"] != f"{years[0]}–{years[-1]}":
            bad.append(r["region"])
    out.append((not bad, "holidays_in_2027, holidays_2027 and holiday_years agree with public-holidays.csv" + (f": {bad}" if bad else "")))
    bad = [f"{h['region']} {h['date']}" for h in hs if h["region"] in UK and date.fromisoformat(h["date"]).weekday() > 4]
    out.append((not bad, "every UK bank holiday is a weekday" + (f": {bad}" if bad else "")))
    # Easter-based days, recomputed (Western Easter; Ukraine follows the Orthodox one and is left out here).
    offsets = {"Good Friday": -2, "Easter Sunday": 0, "Easter Monday": 1, "Ascension Day": 39, "Whit Sunday": 49,
               "Pentecost Sunday": 49, "Whit Monday": 50, "Corpus Christi": 60}
    bad = [f"{h['region']} {h['date']} {h['name']}" for h in hs if h["name"] in offsets
           and date.fromisoformat(h["date"]) != _easter(int(h["date"][:4])) + timedelta(days=offsets[h["name"]])]
    n = sum(h["name"] in offsets for h in hs)
    out.append((not bad and n > 100, f"{n} Easter-based holidays = Easter + offset" + (f": {bad}" if bad else "")))
    # Weekday rules: US, Mexico and Ireland's Monday holidays, Thanksgiving.
    mondays = ("Birthday of Martin Luther King, Jr.", "Washington's Birthday", "Memorial Day", "Labor Day", "Columbus Day",
               "Constitution Day (for 5 February)", "Benito Juárez's birthday (for 21 March)", "Revolution Day (for 20 November)",
               "May bank holiday", "June bank holiday", "August bank holiday", "October bank holiday")
    bad = [f"{h['region']} {h['date']}" for h in hs if (h["name"] in mondays and h["weekday"] != "Monday")
           or (h["name"] == "Thanksgiving Day" and not (h["weekday"] == "Thursday" and 22 <= int(h["date"][8:]) <= 28))]
    out.append((not bad, "Monday holidays fall on Mondays, Thanksgiving on the fourth Thursday" + (f": {bad}" if bad else "")))
    us_obs = [h for h in hs if h["region"] == "united-states" and h["note"].startswith("observed")]
    out.append((all(h["weekday"] in ("Friday", "Monday") for h in us_obs) and len(us_obs) >= 4,
                f"{len(us_obs)} US observed holidays fall on a Friday or Monday"))
    gov = [h for h in hs if h["region"] in UK]
    out.append((len(gov) == 280, f"280 UK bank holidays 2019–2028, the gov.uk list ({len(gov)})"))
    return out


def site_checks(rows, site_dir):
    """The table on shifts/public-holidays-and-rest.html: every region with its rest hours (once the page is synced)."""
    path = os.path.join(site_dir, "shifts", "public-holidays-and-rest.html")
    if not os.path.isfile(path):
        return [(True, "site page shifts/public-holidays-and-rest.html not synced to my_space yet: page check skipped")]
    text = re.sub(r"<[^>]+>", " ", open(path, encoding="utf-8").read())
    missing = [r["region_name"] for r in rows if r["region_name"] not in text or (r["min_daily_rest_hours"] and r["rest_law"].split(",")[0] not in text)]
    return [(not missing, "every region and its statute are on the page" + (f": {missing}" if missing else ""))]
