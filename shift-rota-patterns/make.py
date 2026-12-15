#!/usr/bin/env python3
"""Writes data/shift-rota-patterns.csv and .json: the shift patterns of the shift calendars on zhukovskyi.space and
the presets of the ShiftWise app, each written out day by day and counted.

Read-only sources (git show, nothing is checked out or changed):
  - dredev-tools: calc_math.py (PATTERNS, SHIFT_HOURS) and pages_trades.py (SHIFTS: page, name, where each
    sequence was read), the code that builds zhukovskyi.space/calculators/shifts/;
  - shift-calendar-app (ShiftWise): lib/feature/patterns.dart (PatternPreset.all and the default shift times) and
    lib/l10n/app_en.arb (the English preset names).
A pattern that is on the site and in the app must have the same cycle in both, or this script stops.
Run with this folder as the working directory. Standard library only.
"""
import csv
import json
import os
import re
import subprocess

TOOLS = os.path.expanduser("~/Desktop/mobile_sub_app/devtoolss/dredev-tools")
TOOLS_REF = "site/dataset-doi"
APP = os.path.expanduser("~/Desktop/mobile_sub_app/shift-calendar-app")
APP_REF = "b3a7536"  # main on 2026-11-26
DS = "shift-rota-patterns"
SITE = "https://zhukovskyi.space/calculators/"
VERSION = "1.0.0"

COLUMNS = ["pattern", "name", "cycle", "cycle_runs", "cycle_days", "shifts_per_cycle", "days_off_per_cycle", "shift_types",
           "shift_hours", "hours_per_cycle", "avg_hours_per_week", "days_off_per_year", "longest_run_of_shifts",
           "longest_break_days", "in_shiftwise_app", "site_page", "sequence_source"]

# One letter per kind of day. The site's codes M/A (8-hour morning and afternoon) are the app's e/l (earlies, lates).
SITE_CODE = {"D": "D", "N": "N", "M": "E", "A": "L", "X": "X", "T": "T", "O": "O"}
KIND = {"D": "day", "N": "night", "E": "early", "L": "late", "X": "night", "W": "day (9 to 5)", "T": "day", "F": "24-hour"}


def git_show(repo, ref, path):
    out = subprocess.run(["git", "-C", repo, "show", f"{ref}:{path}"], capture_output=True, text=True)
    if out.returncode:
        raise SystemExit(f"git show {ref}:{path} failed in {repo}: {out.stderr.strip()}")
    return out.stdout


def git_rev(repo, ref):
    return subprocess.run(["git", "-C", repo, "rev-parse", "--short", ref], capture_output=True, text=True).stdout.strip()


def block(text, start, end_pattern):
    """The source text from the line that starts with [start] to the first line matching [end_pattern]."""
    i = text.index(start)
    m = re.compile(end_pattern, re.M).search(text, i)
    return text[i:m.end()]


def site_patterns():
    """{key: (cycle in app letters, hours per shift)} and {key: (page, name, sources)} from dredev-tools."""
    math_src = git_show(TOOLS, TOOLS_REF, "calc_math.py")
    ns = {}
    exec(block(math_src, "def rep(code, n):", r"^SHIFT_HOURS = .*$"), ns)  # our own code: rep(), PATTERNS, SHIFT_HOURS
    trades = git_show(TOOLS, TOOLS_REF, "pages_trades.py")
    ns2 = {}
    exec(block(trades, 'WIKI = ', r"^\}$"), ns2)  # WIKI, SOON, YEAR, SHIFTS (string constants only)
    cycles, pages = {}, {}
    for key, cycle in ns["PATTERNS"].items():
        hours = {ns["SHIFT_HOURS"][c] for c in cycle if c != "O"}
        assert len(hours) == 1, key
        slug, name, h, source, _about = ns2["SHIFTS"][key]
        assert h == hours.pop(), key
        cycles[key] = ("".join(SITE_CODE[c] for c in cycle), h)
        urls = re.findall(r'href="([^"]+)"', source)
        pages[key] = (f"{SITE}shifts/{slug}.html", name, urls or ["defined by its name"])
    return cycles, pages


def dart_list(expr, named):
    """Evaluates the cycle list of a PatternPreset: '..._rep('d', 4)', ''o'', '..._pitmanDays' and the
    'for (final c in X) c == 'd' ? 'n' : 'o'' comprehension."""
    out = []
    pos = 0
    token = re.compile(r"\s*(?:\.\.\._rep\('(\w)',\s*(\d+)\)|'(\w)'|\.\.\._(\w+)|for \(final c in _(\w+)\) c == '(\w)' \? '(\w)' : '(\w)'|//[^\n]*)\s*,?")
    while pos < len(expr):
        if not expr[pos:].strip():
            break
        m = token.match(expr, pos)
        if not m or m.end() == pos:
            raise SystemExit(f"cannot read cycle: {expr[pos:pos + 60]!r}")
        pos = m.end()
        if m.group(1):
            out += [m.group(1)] * int(m.group(2))
        elif m.group(3):
            out.append(m.group(3))
        elif m.group(4):
            out += named[m.group(4)]
        elif m.group(5):
            out += [m.group(7) if c == m.group(6) else m.group(8) for c in named[m.group(5)]]
    return out


def app_presets():
    """[(id, English name, cycle in upper-case letters)] and {letter: (start, end)} from ShiftWise."""
    dart = git_show(APP, APP_REF, "lib/feature/patterns.dart")
    arb = json.loads(git_show(APP, APP_REF, "lib/l10n/app_en.arb"))
    named = {}
    for m in re.finditer(r"static final _(\w+) = \[(.*?)\];", dart, re.S):
        named[m.group(1)] = dart_list(m.group(2), named)
    body = block(dart, "static final all = <PatternPreset>[", r"^  \];$")
    presets = []
    for m in re.finditer(r"PatternPreset\(\s*'(\w+)',\s*\(l\) => l\.(\w+),\s*(?:\[(.*?)\]|const \[\]|_(\w+))\s*(,\s*weekly: true)?,?\s*\)", body, re.S):
        pid, key, expr = m.group(1), m.group(2), m.group(3)
        if pid == "custom":
            continue
        cycle = named[m.group(4)] if m.group(4) else dart_list(expr, named)
        presets.append((pid, arb[key], "".join(c.upper() for c in cycle)))
    if len(presets) != body.count("PatternPreset(") - 1:  # every preset but 'custom' was read
        raise SystemExit(f"read {len(presets)} presets of {body.count('PatternPreset(') - 1}")
    times = {}
    for m in re.finditer(r"ShiftType\(\s*id: '(\w)',.*?start: (\d+) \* 60, end: (\d+) \* 60", dart, re.S):
        times[m.group(1).upper()] = (int(m.group(2)), int(m.group(3)))
    return presets, times


def hours_of(start, end):
    return ((end - start) % 24) or 24


def runs_text(cycle):
    """'D×4 O×4': the cycle as runs of the same letter."""
    return " ".join(f"{m.group(0)[0]}×{len(m.group(0))}" for m in re.finditer(r"(.)\1*", cycle))


def longest(cycle, pred):
    best = cur = 0
    for x in cycle * 2:
        cur = cur + 1 if pred(x) else 0
        best = max(best, cur)
    return min(best, len(cycle))


def num(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s


def main():
    site_cycles, site_pages = site_patterns()
    presets, times = app_presets()
    app = {pid: (name, cycle) for pid, name, cycle in presets}
    keys = list(site_cycles) + [pid for pid, _, _ in presets if pid not in site_cycles]
    rows = []
    for key in keys:
        in_app = key in app
        if key in site_cycles:
            cycle, hours = site_cycles[key]
            page, name, sources = site_pages[key]
            if in_app and app[key][1] != cycle:
                raise SystemExit(f"{key}: site cycle {cycle} != app cycle {app[key][1]}")
        else:
            name, cycle = app[key]
            page, sources = "", ["ShiftWise app preset (lib/feature/patterns.dart)"]
            lengths = {hours_of(*times[c]) for c in cycle if c != "O"}
            assert len(lengths) == 1, key
            hours = lengths.pop()
        letters = [c for c in dict.fromkeys(cycle) if c != "O"]
        types = "; ".join(
            f"{c} = {KIND[c]}, {hours} h" + (f" ({times[c][0]:02d}:00–{times[c][1]:02d}:00)" if in_app and c in times else "")
            for c in letters) + "; O = off"
        n = len(cycle)
        work = sum(c != "O" for c in cycle)
        per_cycle = work * hours
        rows.append({
            "pattern": key, "name": name, "cycle": cycle, "cycle_runs": runs_text(cycle), "cycle_days": n,
            "shifts_per_cycle": work, "days_off_per_cycle": n - work, "shift_types": types, "shift_hours": hours,
            "hours_per_cycle": per_cycle, "avg_hours_per_week": num(per_cycle / n * 7),
            "days_off_per_year": num((n - work) / n * 365.25), "longest_run_of_shifts": longest(cycle, lambda x: x != "O"),
            "longest_break_days": longest(cycle, lambda x: x == "O"), "in_shiftwise_app": "yes" if in_app else "no",
            "site_page": page, "sequence_source": " ".join(sources),
        })
    os.makedirs("data", exist_ok=True)
    with open(f"data/{DS}.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows({k: str(v) for k, v in r.items()} for r in rows)
    meta = {
        "title": "Shift rota patterns, day by day, with hours and days off",
        "version": VERSION,
        "license": "CC-BY-4.0",
        "url": f"{SITE}shifts/",
        "sources": {
            "dredev-tools": f"calc_math.py and pages_trades.py at {git_rev(TOOLS, TOOLS_REF)} (the code of {SITE}shifts/)",
            "shiftwise": f"lib/feature/patterns.dart and lib/l10n/app_en.arb at {APP_REF}",
            "formulas": "avg_hours_per_week = hours_per_cycle / cycle_days * 7; days_off_per_year = days_off_per_cycle / cycle_days * 365.25",
        },
        "rows": [{k: (str(v) if not isinstance(v, int) else v) for k, v in r.items()} for r in rows],
    }
    with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{DS}: {len(rows)} patterns")


if __name__ == "__main__":
    main()
