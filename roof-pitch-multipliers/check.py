"""Value checks for roof-pitch-multipliers (see validate.py and PLUGIN.md)."""
import math
import os
import re


def _f(v):
    return float(v)


# half a unit of the last decimal written (make.py rounding), plus float slack
TOL = {"angle_deg": 5.1e-5, "grade_pct": 5.1e-3, "slope_factor": 5.1e-6, "hip_valley_factor": 5.1e-6,
       "common_rafter_in_per_ft_run": 5.1e-5, "hip_rafter_in_per_ft_run": 5.1e-5}


def checks(rows):
    out = [(len(rows) == 24 and [int(r["rise_in"]) for r in rows] == list(range(1, 25)), "24 rows, rise 1 to 24 in per 12")]
    bad = []
    for r in rows:
        rise = int(r["rise_in"])
        exp = {"angle_deg": math.degrees(math.atan(rise / 12)), "grade_pct": rise / 12 * 100,
               "slope_factor": math.hypot(12, rise) / 12, "hip_valley_factor": math.sqrt(288 + rise ** 2) / 12,
               "common_rafter_in_per_ft_run": math.hypot(12, rise), "hip_rafter_in_per_ft_run": math.sqrt(288 + rise ** 2)}
        for k, v in exp.items():
            if abs(_f(r[k]) - v) > TOL[k]:
                bad.append(f"{r['pitch']} {k}={r[k]} expected {v:.6f}")
        if r["pitch"] != f"{rise}/12" or r["run_in"] != "12":
            bad.append(f"{r['pitch']} label/run")
        # internal consistency: rafter inches = 12 × factor, tan(angle) = grade
        if abs(_f(r["common_rafter_in_per_ft_run"]) - 12 * _f(r["slope_factor"])) > 1e-3 \
                or abs(math.tan(math.radians(_f(r["angle_deg"]))) * 100 - _f(r["grade_pct"])) > 0.01:
            bad.append(f"{r['pitch']} inconsistent")
    out.append((not bad, "angle, grade, slope and hip factors, rafter inches recomputed" + (": " + "; ".join(bad) if bad else "")))
    return out


def _page_checks(rows, site_dir):
    """The chart on roofing/roof-pitch-multiplier-chart.html (rows 1/12 to 12/12, printed to 3 decimals)."""
    path = os.path.join(site_dir, "roofing", "roof-pitch-multiplier-chart.html")
    if not os.path.isfile(path):
        return [(False, f"site page missing: {path}")]
    html = open(path, encoding="utf-8").read()
    body = html.split("<tbody>", 1)[1].split("</tbody>", 1)[0]
    site = {}
    for tr in re.findall(r"<tr>(.*?)</tr>", body, re.S):
        cells = [re.sub("<[^>]+>", "", c).strip() for c in re.findall(r"<td>(.*?)</td>", tr, re.S)]
        site[cells[0]] = cells
    mine = {r["pitch"]: r for r in rows}
    bad = []
    for pitch, s in site.items():
        r = mine.get(pitch)
        if not r:
            bad.append(f"{pitch} not in data")
            continue
        angle, slope, hip, grade = float(s[1].rstrip("°")), float(s[2]), float(s[3]), float(s[4].split()[0])
        if abs(angle - _f(r["angle_deg"])) > 0.0501 or abs(slope - _f(r["slope_factor"])) > 0.00051 \
                or abs(hip - _f(r["hip_valley_factor"])) > 0.00051 or abs(grade - _f(r["grade_pct"])) > 0.501:
            bad.append(f"{pitch}: site={s[1:]} data={[r['angle_deg'], r['slope_factor'], r['hip_valley_factor'], r['grade_pct']]}")
    ok = len(site) == 12 and not bad
    return [(ok, f"angle, slope, hip factor, grade = the chart on roof-pitch-multiplier-chart.html ({len(site)} rows)"
             + (": " + "; ".join(bad) if bad else ""))]


def _git_show(repo, path, ref="HEAD"):
    import subprocess
    try:
        return subprocess.run(["git", "-C", repo, "show", f"{ref}:{path}"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return None



def site_checks(rows, site_dir):
    """The chart on the page, plus the same formulas in the app and the site build (read-only, git show HEAD)."""
    out = _page_checks(rows, site_dir)
    home = os.path.expanduser("~/Desktop/mobile_sub_app")
    dart = _git_show(os.path.join(home, "roofcalc-app"), "lib/feature/roof.dart")
    out.append((dart is not None and "math.sqrt(144 + rise * rise) / 12" in dart and "math.sqrt(288 + rise * rise) / 12" in dart,
                "RoofCalc roof.dart (HEAD) uses the same slope and hip/valley formulas"))
    py = _git_show(os.path.join(home, "devtoolss", "dredev-tools"), "calc_math.py")
    out.append((py is not None and "math.sqrt(144 + rise * rise) / 12" in py and "math.sqrt(288 + rise * rise) / 12" in py
                and "math.degrees(math.atan(rise / 12))" in py,
                "dredev-tools calc_math.py (HEAD) uses the same slope, hip/valley and angle formulas"))
    return out
