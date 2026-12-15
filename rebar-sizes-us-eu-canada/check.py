"""Value checks for rebar-sizes-us-eu-canada (see validate.py and PLUGIN.md).

PRINTED holds, for comparison only, the nominal diameter and the nominal mass that the free tables named in make.py
print for each size (read 2026-11-26). They are not in the dataset: the dataset computes area and mass itself.
"""
import math
import os
import re
import subprocess

STEEL = 7850.0
# designation: (nominal diameter as printed, nominal mass as printed, unit of both)
PRINTED = {  # Caltrans Bridge Design Details 13.1 (Sept 2025), Table 13.1.1: in, lb/ft
    "#3": (0.375, 0.376), "#4": (0.500, 0.668), "#5": (0.625, 1.043), "#6": (0.750, 1.502), "#7": (0.875, 2.044),
    "#8": (1.000, 2.670), "#9": (1.128, 3.400), "#10": (1.270, 4.303), "#11": (1.410, 5.313), "#14": (1.693, 7.650),
    "#18": (2.257, 13.600),
    # Hong Kong CEDD CS2:2012, Table 2: mm, kg/m
    "Ø6": (6, 0.222), "Ø8": (8, 0.395), "Ø10": (10, 0.617), "Ø12": (12, 0.888), "Ø16": (16, 1.579), "Ø20": (20, 2.466),
    "Ø25": (25, 3.854), "Ø32": (32, 6.313), "Ø40": (40, 9.864),
    # RSIC Manual of Standard Practice, 5th Canadian edition (2020), Table 1A: mm, kg/m
    "10M": (11.3, 0.785), "15M": (16.0, 1.570), "20M": (19.5, 2.355), "25M": (25.2, 3.925), "30M": (29.9, 5.495),
    "35M": (35.7, 7.850), "45M": (43.7, 11.775), "55M": (56.4, 19.625),
}
TOL = {"nominal_diameter_mm": 5.1e-4, "nominal_diameter_in": 5.1e-5, "area_mm2": 5.1e-3, "area_in2": 5.1e-5,
       "mass_kg_per_m": 5.1e-5, "weight_lb_per_ft": 5.1e-5}


def _f(v):
    return float(v)


def expected(d_mm):
    a = math.pi / 4 * d_mm ** 2
    kg = a * 1e-6 * STEEL
    return {"nominal_diameter_in": d_mm / 25.4, "area_mm2": a, "area_in2": a / 645.16, "mass_kg_per_m": kg,
            "weight_lb_per_ft": kg * 0.3048 / 0.45359237}


def checks(rows):
    out = []
    by = {}
    for r in rows:
        by.setdefault(r["system"], []).append(r["designation"])
    out.append((by.get("US") == ["#3", "#4", "#5", "#6", "#7", "#8", "#9", "#10", "#11", "#14", "#18"]
                and by.get("EU") == ["Ø6", "Ø8", "Ø10", "Ø12", "Ø14", "Ø16", "Ø20", "Ø25", "Ø28", "Ø32", "Ø40"]
                and by.get("CA") == ["10M", "15M", "20M", "25M", "30M", "35M", "45M", "55M"] and len(rows) == 30,
                "30 sizes: US #3–#18, EU Ø6–Ø40, CA 10M–55M, in order"))
    bad = []
    for r in rows:
        # US sizes are defined in inches: recompute from the inch value, not the rounded mm
        d = _f(r["nominal_diameter_in"]) * 25.4 if r["system"] == "US" else _f(r["nominal_diameter_mm"])
        for k, v in expected(d).items():
            if abs(_f(r[k]) - v) > TOL[k]:
                bad.append(f"{r['designation']} {k}={r[k]} expected {v:.6f}")
        std = {"US": "ASTM A615/A615M", "EU": "EN 10080", "CA": "CSA G30.18"}[r["system"]]
        if r["standard"] != std:
            bad.append(f"{r['designation']} standard {r['standard']}")
        if abs(_f(r["nominal_diameter_mm"]) - d) > TOL["nominal_diameter_mm"]:
            bad.append(f"{r['designation']} mm ≠ in × 25.4")
        if r["system"] == "EU" and abs(d - float(r["designation"][1:])) > 1e-9:
            bad.append(f"{r['designation']} diameter {d} is not its name")
    out.append((not bad, "area, in², kg/m and lb/ft recomputed from the nominal diameter" + (": " + "; ".join(bad) if bad else "")))
    bad, worst = [], (0.0, "")
    for r in rows:
        p = PRINTED.get(r["designation"])
        checked = r["diameter_checked_in"]
        if not p:
            if checked:
                bad.append(f"{r['designation']}: marked {checked} but not in the printed tables")
            continue
        us = r["system"] == "US"
        d = _f(r["nominal_diameter_in"] if us else r["nominal_diameter_mm"])
        if abs(d - p[0]) > (5.1e-5 if us else 5.1e-4) or not checked:
            bad.append(f"{r['designation']}: diameter {d} printed {p[0]}")
        mass = _f(r["weight_lb_per_ft"] if us else r["mass_kg_per_m"])
        gap = abs(mass - p[1]) / p[1]
        worst = max(worst, (gap, r["designation"]))
    out.append((not bad, "nominal diameters = the free published tables (Caltrans BDD 13.1, HK CS2:2012, RSIC MOSP 2020)"
                + (": " + "; ".join(bad) if bad else "")))
    out.append((worst[0] <= 0.006, f"computed mass within 0.6 % of the printed nominal mass (largest gap {worst[0] * 100:.2f} %, {worst[1]})"))
    return out


def _git_show(repo, path, ref="HEAD"):
    try:
        return subprocess.run(["git", "-C", repo, "show", f"{ref}:{path}"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None


PAGE = "concrete/rebar-size-chart.html"
TOOLS = os.path.expanduser("~/Desktop/mobile_sub_app/devtoolss/dredev-tools")


def _page_rows(html):
    """Rows of the three size tables (7 cells, the first a bar designation): {designation: [cells]}.
    The "closest sizes" table has 4 cells and is left out."""
    found = {}
    for tr in re.findall(r"<tr>(.*?)</tr>", html, re.S):
        cells = [re.sub("<[^>]+>", "", c).strip() for c in re.findall(r"<td>(.*?)</td>", tr, re.S)]
        if len(cells) == 7 and re.fullmatch(r"#\d+|Ø\d+|\d+M", cells[0]):
            found[cells[0]] = cells
    return found


def site_checks(rows, site_dir):
    out = []
    # 1. The SlabCalc app: its bar list (diameter in inches, lb/ft) agrees with this table.
    dart = _git_show(os.path.expanduser("~/Desktop/mobile_sub_app/slabcalc-app"), "lib/feature/calc.dart")
    mine = {r["designation"]: r for r in rows}
    bad, n = [], 0
    if dart:
        for label, d_expr, w_expr in re.findall(r"RebarSize\('([^']+)', ([^,]+), ([^)]+?)\)", dart):
            r = mine.get(label)
            if not r:
                bad.append(f"{label} not in data")
                continue
            n += 1
            d_in = eval(d_expr.replace("_mmPerIn", "25.4"), {})  # noqa: S307  numeric literals from our own app
            lb = eval(w_expr.replace("_lbPerFtPerKgPerM", "(0.3048 / 0.45359237)"), {})  # noqa: S307
            if abs(d_in - _f(r["nominal_diameter_in"])) > 5.1e-5 or abs(lb - _f(r["weight_lb_per_ft"])) / lb > 0.006:
                bad.append(f"{label}: app {d_in:.4f} in {lb:.4f} lb/ft, data {r['nominal_diameter_in']} {r['weight_lb_per_ft']}")
    out.append((dart is not None and n >= 13 and not bad,
                f"SlabCalc calc.dart (HEAD): {n} bars, same diameters, weights within 0.6 %" + (": " + "; ".join(bad) if bad else "")))
    # 2. The chart page: the published site if it has the page, else the dredev-tools branch that adds it.
    path = os.path.join(site_dir, PAGE)
    if os.path.isfile(path):
        html, where = open(path, encoding="utf-8").read(), PAGE
    else:
        html = _git_show(TOOLS, f"site/{PAGE}", "site/od-roof-rebar") or _git_show(TOOLS, f"site/{PAGE}")
        where = f"dredev-tools site/{PAGE} (not on the published site yet)"
    if html is None:
        return out + [(False, f"{PAGE} not found on the site or in dredev-tools")]
    site, bad = _page_rows(html), []
    for r in rows:
        s = site.get(r["designation"])
        if not s:
            bad.append(f"{r['designation']} missing")
            continue
        # columns: bar, diameter mm, diameter in, area mm², area in², kg/m, lb/ft
        # columns: bar, diameter mm, diameter in, area mm², area in², kg/m, lb/ft; the page rounds to these decimals
        cols = [("nominal_diameter_mm", 1), ("nominal_diameter_in", 3), ("area_mm2", 1), ("area_in2", 3),
                ("mass_kg_per_m", 3), ("weight_lb_per_ft", 3)]
        got = [float(c.split()[0].replace(",", "")) for c in s[1:7]]
        if len(got) != 6 or any(abs(g - _f(r[k])) > 0.5 * 10 ** -dec + 1e-4 for g, (k, dec) in zip(got, cols)):
            bad.append(f"{r['designation']}: page={s[1:7]}")
    out.append((len(site) == len(rows) and not bad, f"diameter, area, mass = the tables on {where} ({len(site)} rows)"
                + (": " + "; ".join(bad) if bad else "")))
    return out
