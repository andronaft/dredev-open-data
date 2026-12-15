"""Value checks for shift-rota-patterns (validate.py runs them): every count is recomputed from the cycle string."""
import os
import re
from html.parser import HTMLParser

HOURS_OF_LETTER = {"D": 12, "N": 12, "E": 8, "L": 8, "X": 8, "T": 10, "W": 8, "F": 24}


def _longest(cycle, pred):
    best = cur = 0
    for x in cycle * 2:
        cur = cur + 1 if pred(x) else 0
        best = max(best, cur)
    return min(best, len(cycle))


def checks(rows):
    out = [(len(rows) == 13, f"13 patterns ({len(rows)})"),
           (len({r["pattern"] for r in rows}) == len(rows), "pattern keys are unique")]
    bad = []
    for r in rows:
        c = r["cycle"]
        n, work = len(c), sum(x != "O" for x in c)
        h = int(r["shift_hours"])
        runs = " ".join(f"{m.group(0)[0]}×{len(m.group(0))}" for m in re.finditer(r"(.)\1*", c))
        ok = (set(c) <= set(HOURS_OF_LETTER) | {"O"} and {HOURS_OF_LETTER[x] for x in c if x != "O"} == {h}
              and runs == r["cycle_runs"] and int(r["cycle_days"]) == n and int(r["shifts_per_cycle"]) == work
              and int(r["days_off_per_cycle"]) == n - work and int(r["hours_per_cycle"]) == work * h
              and abs(float(r["avg_hours_per_week"]) - work * h / n * 7) < 0.005
              and abs(float(r["days_off_per_year"]) - (n - work) / n * 365.25) < 0.005
              and int(r["longest_run_of_shifts"]) == _longest(c, lambda x: x != "O")
              and int(r["longest_break_days"]) == _longest(c, lambda x: x == "O")
              and r["in_shiftwise_app"] in ("yes", "no") and (r["site_page"] or r["in_shiftwise_app"] == "yes"))
        if not ok:
            bad.append(r["pattern"])
    out.append((not bad, "counts, hours per week and days off per year recomputed from each cycle" + (f": {bad}" if bad else "")))
    four_crew = [r["pattern"] for r in rows if r["pattern"] in ("4on4off", "pitman", "dupont", "continental")]
    out.append((len(four_crew) == 4 and all(float(r["avg_hours_per_week"]) == 42 for r in rows if r["pattern"] in four_crew),
                "the four-crew 24/7 rotas average 42 h a week (8,766 h a year ÷ 4 crews)"))
    return out


class _Table(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.row, self.cell = [], None, None

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = ""

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(self.cell.strip())
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell += data


def site_checks(rows, site_dir):
    """The comparison table on shifts/index.html: cycle, shift length, shifts per cycle, average week, days off a year."""
    path = os.path.join(site_dir, "shifts", "index.html")
    if not os.path.isfile(path):
        return [(False, f"site page not found: {path}")]
    p = _Table()
    p.feed(open(path, encoding="utf-8").read())
    site = {r[0]: r for r in p.rows if len(r) == 8 and r[1].endswith(" days")}
    on_site = [r for r in rows if r["site_page"]]
    bad = []
    for r in on_site:
        s = site.get(r["name"])
        if not s or s[1] != f'{r["cycle_days"]} days' or s[2] != f'{r["shift_hours"]} h' or s[3] != r["shifts_per_cycle"] \
                or s[4] != f'{float(r["avg_hours_per_week"]):.1f} h' or s[5] != f'{float(r["days_off_per_year"]):.0f}' \
                or s[6] != r["longest_run_of_shifts"] or s[7] != f'{r["longest_break_days"]} days':
            bad.append(f'{r["name"]}: site={s} data={[r["cycle_days"], r["shift_hours"], r["avg_hours_per_week"], r["days_off_per_year"]]}')
    return [(len(site) == len(on_site) and not bad, f"{len(on_site)} site patterns = the comparison table on shifts/index.html"
             + (": " + "; ".join(bad) if bad else ""))]
