#!/usr/bin/env python3
"""Checks the open datasets.

    python3 validate.py              # everything: the files themselves + every value against the published site
    python3 validate.py --data-only  # only the checks that need nothing but this folder (also works in the GitHub repo)

Part 1, the files (always):
  - CSV and JSON hold the same rows; the columns are the ones in metadata.py (or the README) in the same order;
  - every column is described in the dataset's README; row counts; no empty cells where there must be a value;
  - unit conversions recomputed (°F→°C, psig→psia→kPa, cmil→mm², AWG formula, resistance);
  - CITATION.cff, .zenodo.json, Kaggle and Hugging Face metadata agree on version, licence and title;
  - Kaggle limits: title 6–50 characters, subtitle 20–80; JSON-LD description 50–5000.

Part 2, against the site (default; needs ~/Desktop/my_space, read only):
  - refrigerant-pt: CSV and JSON are byte-identical to the files the site publishes;
  - refrigerant-gwp-safety: GWP, ODP and safety class equal the values on each /calculators/hvac/pt-chart/r-*.html page;
  - nec-edition-by-state: edition, effective date and note equal the table on nec-edition-by-state.html, and the
    homeowner answers equal the second table there;
  - awg-to-mm2: mm², circular mils and the next IEC size equal the table on awg-to-mm2.html.
Exit code 1 on any failure.
"""
import csv
import json
import math
import os
import re
import sys
from datetime import date
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.expanduser("~/Desktop/my_space/src/calculators")
DATASETS = ["refrigerant-pt", "refrigerant-gwp-safety", "nec-edition-by-state", "awg-to-mm2"]
# Folders that describe themselves (spec.json) bring their own value checks in check.py:
#   def checks(rows) -> [(bool, message)]                 data-only checks
#   def site_checks(rows, site_dir) -> [(bool, message)]  optional, against the published site
PLUGINS = sorted(d for d in os.listdir(HERE) if os.path.isfile(os.path.join(HERE, d, "spec.json")))
DATASETS += [d for d in PLUGINS if d not in DATASETS]
FAIL = []
OK = []


def check(cond, msg):
    (OK if cond else FAIL).append(msg)
    return cond


def load_csv(ds):
    path = os.path.join(HERE, ds, "data", f"{ds}.csv")
    with open(path, encoding="utf-8", newline="") as f:
        r = csv.reader(f)
        header = next(r)
        rows = [dict(zip(header, line)) for line in r]
    return header, rows


def load_json(ds):
    return json.load(open(os.path.join(HERE, ds, "data", f"{ds}.json"), encoding="utf-8"))


def fnum(v):
    return None if v in ("", None) else float(v)


# ------------------------------------------------------------------ part 1: the files

def spec():
    try:
        sys.path.insert(0, HERE)
        import metadata
        return metadata
    except ImportError:  # in the GitHub repo there is no metadata.py: fall back to the README tables
        return None


def readme_columns(ds):
    text = open(os.path.join(HERE, ds, "README.md"), encoding="utf-8").read()
    part = text.split("## Columns", 1)[1].split("\n## ", 1)[0]
    return re.findall(r"^\| `([a-z0-9_]+)` \|", part, re.M)


def check_files(ds, meta):
    header, rows = load_csv(ds)
    cols = [c[0] for c in meta.SPEC[ds]["columns"]] if meta else readme_columns(ds)
    check(header == cols, f"{ds}: CSV columns = metadata columns")
    check(set(cols) <= set(readme_columns(ds)) and len(readme_columns(ds)) == len(cols),
          f"{ds}: README describes exactly the CSV columns")
    j = load_json(ds)
    jrows = j["rows"] if "rows" in j else None
    if jrows is not None:
        same = len(jrows) == len(rows) and all(
            all(("" if jr[c] is None else str(jr[c])) == cr[c] for c in cols) for jr, cr in zip(jrows, rows))
        check(same, f"{ds}: JSON rows = CSV rows ({len(rows)})")
    if meta:
        s = meta.SPEC[ds]
        cff = open(os.path.join(HERE, ds, "CITATION.cff"), encoding="utf-8").read()
        z = json.load(open(os.path.join(HERE, ds, ".zenodo.json"), encoding="utf-8"))
        k = json.load(open(os.path.join(HERE, ds, "dataset-metadata.json"), encoding="utf-8"))
        hf = open(os.path.join(HERE, ds, "huggingface.yml"), encoding="utf-8").read()
        ld = json.loads(re.sub(r"</?script[^>]*>", "", open(os.path.join(HERE, ds, "schema-org-dataset.jsonld"), encoding="utf-8").read()))
        check(f'version: "{s["version"]}"' in cff and z["version"] == s["version"] == ld["version"],
              f"{ds}: version {s['version']} in CITATION.cff, .zenodo.json, JSON-LD")
        if "version" in j:
            check(j["version"] == s["version"], f"{ds}: version in the data JSON = {s['version']}")
        check("license: CC-BY-4.0" in cff and z["license"] == "cc-by-4.0" and k["licenses"] == [{"name": "CC-BY-4.0"}]
              and "license: cc-by-4.0" in hf and ld["license"] == "https://creativecommons.org/licenses/by/4.0/",
              f"{ds}: CC BY 4.0 everywhere")
        check(6 <= len(k["title"]) <= 50, f"{ds}: Kaggle title {len(k['title'])} chars (6–50)")
        check(20 <= len(k["subtitle"]) <= 80, f"{ds}: Kaggle subtitle {len(k['subtitle'])} chars (20–80)")
        check([f["name"] for f in k["resources"][0]["schema"]["fields"]] == cols, f"{ds}: Kaggle schema lists all columns in order")
        check(50 <= len(ld["description"]) <= 5000, f"{ds}: JSON-LD description {len(ld['description'])} chars (50–5000)")
        check(z["upload_type"] == "dataset" and z["creators"] and z["description"], f"{ds}: .zenodo.json has the required fields")
    return header, rows


def check_values(ds, rows):
    n = len(rows)
    if ds == "refrigerant-pt":
        check(n == 883 and len({r["refrigerant"] for r in rows}) == 22, f"{ds}: 883 rows, 22 refrigerants")
        bad = 0
        for r in rows:
            f, c = float(r["temp_f"]), float(r["temp_c"])
            bad += abs((f - 32) * 5 / 9 - c) > 0.006
            for side in ("liquid", "vapor"):
                g, a, k = fnum(r[f"{side}_psig"]), fnum(r[f"{side}_psia"]), fnum(r[f"{side}_kpa"])
                if g is None:
                    bad += a is not None or k is not None
                    continue
                bad += abs(g + 14.695949 - a) > 0.06 or abs(a * 6.894757 - k) > 0.11
            bad += r["source"] not in ("arkema-2025", "arkema-2019", "chemours-yf", "coolprop")
        check(bad == 0, f"{ds}: °F→°C, psig→psia→kPa and source ids hold on every row ({bad} bad)")
    elif ds == "refrigerant-gwp-safety":
        check(n == 22, f"{ds}: 22 rows")
        pt = {r["refrigerant"] for r in csv.DictReader(open(os.path.join(HERE, "refrigerant-pt", "data", "refrigerant-pt.csv"), encoding="utf-8"))}
        check({r["refrigerant"] for r in rows} == pt, f"{ds}: same 22 refrigerants as refrigerant-pt")
        check(all(r["gwp_source"].startswith("https://www.epa.gov/") for r in rows), f"{ds}: every GWP from epa.gov")
        check(all((float(r["odp"]) == 0) == (r["odp_source"] == "") for r in rows), f"{ds}: ODP source present exactly when ODP > 0")
        check(all(r["safety_class"] in ("A1", "A2L", "A3", "B2L") for r in rows), f"{ds}: safety classes valid")
    elif ds == "nec-edition-by-state":
        check(n == 52 and len({r["state_code"] for r in rows}) == 52, f"{ds}: 52 unique rows (50 states, DC, PR)")
        ok = True
        for r in rows:
            if r["status"] == "statewide":
                ok &= r["nec_edition"] in ("2008", "2011", "2014", "2017", "2020", "2023", "2026")
                ok &= bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", r["effective_date"]))
                ok &= date.fromisoformat(r["effective_date"]) <= date.fromisoformat(r["checked_date"]) or "from" in r["note"]
            else:
                ok &= r["nec_edition"] == "" and r["effective_date"] == ""
            ok &= r["homeowner_may_wire"] in ("", "yes", "no", "local")
            ok &= (r["homeowner_may_wire"] == "") == (r["homeowner_source"] == "")
            ok &= r["status"] == "unconfirmed" or r["edition_source"].startswith("http")
        check(ok, f"{ds}: editions, ISO dates, statuses and sources consistent on every row")
    elif ds == "awg-to-mm2":
        check(n == 20, f"{ds}: 20 sizes")
        mm2_per_cmil = math.pi / 4 * 0.0254 ** 2
        bad = 0
        for r in rows:
            cmil, mm2 = float(r["area_cmil"]), float(r["area_mm2"])
            d = float(r["diameter_in"])
            bad += abs(cmil * mm2_per_cmil - mm2) > 0.0002
            bad += abs((d * 1000) ** 2 - cmil) / cmil > 0.0003
            bad += abs(float(r["diameter_mm"]) - d * 25.4) > 0.0003
            bad += abs(float(r["area_cmil_printed"]) - cmil) / cmil > 0.003
            if r["awg"]:
                a = r["awg"]
                g = 1 - int(a[0]) if a.endswith("/0") else int(a)
                bad += abs(0.005 * 92 ** ((36 - g) / 39) - d) > 0.000006
            # relative: area_mm2 is rounded to 0.0001 mm², which shifts the resistance of 18 AWG by ~0.006 %
            bad += abs(0.017241 / mm2 * 1000 / float(r["r20_cu_ohm_per_km"]) - 1) > 0.0002
            bad += abs(0.028264 / mm2 * 1000 / float(r["r20_al_ohm_per_km"]) - 1) > 0.0002
            bad += abs(float(r["r20_cu_ohm_per_km"]) * 0.3048 / float(r["r20_cu_ohm_per_kft"]) - 1) > 0.0002
        check(bad == 0, f"{ds}: AWG formula, cmil→mm², printed cmil within 0.3 %, resistance ({bad} bad)")
        # Known reference points (independent of the formula): 12 AWG solid Cu ≈ 1.588 Ω/1000 ft at 20 °C.
        r12 = next(r for r in rows if r["size"] == "12 AWG")
        check(abs(float(r12["r20_cu_ohm_per_kft"]) - 1.588) < 0.002, f"{ds}: 12 AWG copper 1.588 Ω/1000 ft at 20 °C")


# ------------------------------------------------------------------ part 2: against the site

class Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.row, self.cell = [], None, None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
        elif tag == "tr" and self.tables:
            self.row = []
            self.tables[-1].append(self.row)
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


def site_tables(rel):
    p = Tables()
    p.feed(open(os.path.join(SITE, rel), encoding="utf-8").read())
    return p.tables


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def site_date(text):
    if text in ("—", ""):
        return ""
    d, m, y = text.split()
    return f"{y}-{MONTHS.index(m[:3]) + 1:02d}-{int(d):02d}"


def against_site(ds, rows):
    if ds == "refrigerant-pt":
        for name in ("refrigerant-pt.csv", "refrigerant-pt.json"):
            a = open(os.path.join(HERE, ds, "data", name), "rb").read()
            b = open(os.path.join(SITE, "hvac", "data", name), "rb").read()
            check(a == b, f"{ds}: data/{name} identical to the site's /calculators/hvac/data/{name}")
    elif ds == "refrigerant-gwp-safety":
        bad = []
        for r in rows:
            info = {row[0]: row[1] for t in site_tables(f"hvac/pt-chart/{r['refrigerant'].lower()}.html") for row in t if len(row) == 2}
            gwp = info.get("GWP (100-year)", "")
            shown = gwp.split(" per ")[0].replace(",", "")
            if float(shown) != float(r["gwp_100yr"]) or r["gwp_basis"] not in gwp:
                bad.append(f"{r['refrigerant']} GWP site={gwp[:40]!r} data={r['gwp_100yr']}")
            odp = info.get("Ozone depletion potential", "")
            site_odp = float(re.match(r"[\d.]+", odp).group()) if odp else 0.0
            if site_odp != float(r["odp"]):
                bad.append(f"{r['refrigerant']} ODP site={site_odp} data={r['odp']}")
            if not info.get("Safety class", "").startswith(r["safety_class"] + " "):
                bad.append(f"{r['refrigerant']} class site={info.get('Safety class', '')[:10]!r} data={r['safety_class']}")
        check(not bad, f"{ds}: GWP, ODP, safety class = the 22 PT chart pages" + (": " + "; ".join(bad) if bad else ""))
    elif ds == "nec-edition-by-state":
        states, owners = site_tables("electrical/nec-edition-by-state.html")[:2]
        site = {row[0]: row for row in states[1:]}
        bad = []
        for r in rows:
            s = site.get(r["state"])
            if not s:
                bad.append(f"{r['state']} missing on the site")
                continue
            ed = {"statewide": f"NEC {r['nec_edition']}", "local_adoption": "No statewide edition",
                  "unconfirmed": "Not confirmed"}[r["status"]]
            if s[1] != ed or site_date(s[2]) != r["effective_date"] or (s[3] if s[3] != "—" else "") != r["note"]:
                bad.append(f"{r['state']}: site={s[1:]} data={[ed, r['effective_date'], r['note'][:40]]}")
        check(len(site) == len(rows) and not bad, f"{ds}: edition, date, note = site table, {len(rows)} rows" + (": " + "; ".join(bad) if bad else ""))
        word = {"yes": "Yes", "no": "No", "local": "Decided by the city or county"}
        site_own = {row[0]: row for row in owners[1:]}
        mine = {r["state"]: r for r in rows if r["homeowner_may_wire"]}
        bad = [st for st, r in mine.items()
               if st not in site_own or site_own[st][1] != word[r["homeowner_may_wire"]]
               or (r["homeowner_condition"] and site_own[st][2] != r["homeowner_condition"])]
        check(set(mine) == set(site_own) and not bad, f"{ds}: homeowner answers = site table ({len(mine)} states)" + (f": {bad}" if bad else ""))
    elif ds == "awg-to-mm2":
        table = site_tables("electrical/awg-to-mm2.html")[0]
        site = {row[0]: row for row in table[1:]}
        bad = []
        for r in rows:
            s = site.get(r["size"])
            if not s:
                bad.append(f"{r['size']} missing")
                continue
            site_mm2 = float(s[1].split()[0])
            site_cmil = int(s[2].replace(",", ""))
            site_iec = float(s[3].split()[0])
            # the site prints mm² from the rounded cmil; the data computes it exactly: allow the rounding (≤ 0.4 %)
            if site_cmil != int(r["area_cmil_printed"]) or abs(site_mm2 - float(r["area_mm2"])) / site_mm2 > 0.004 \
                    or site_iec != float(r["next_iec_60228_mm2"]):
                bad.append(f"{r['size']}: site={s[1:]} data={[r['area_mm2'], r['area_cmil_printed'], r['next_iec_60228_mm2']]}")
        check(len(site) == len(rows) and not bad, f"{ds}: mm², cmil, next IEC size = site table" + (": " + "; ".join(bad) if bad else ""))


def plugin_checks(ds):
    path = os.path.join(HERE, ds, "check.py")
    if not os.path.isfile(path):
        check(False, f"{ds}: check.py missing")
        return None
    import importlib.util
    spec_ = importlib.util.spec_from_file_location(f"check_{ds.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(mod)
    return mod


def main():
    data_only = "--data-only" in sys.argv
    meta = spec()
    for ds in DATASETS:
        _h, rows = check_files(ds, meta)
        plugin = plugin_checks(ds) if ds in PLUGINS else None
        if plugin:
            for cond, msg in plugin.checks(rows):
                check(cond, f"{ds}: {msg}")
            if not data_only and hasattr(plugin, "site_checks"):
                for cond, msg in plugin.site_checks(rows, SITE):
                    check(cond, f"{ds}: {msg}")
            continue
        check_values(ds, rows)
        if not data_only:
            if not os.path.isdir(SITE):
                check(False, f"site sources not found at {SITE}: run with --data-only")
                break
            against_site(ds, rows)
    for m in OK:
        print("ok  ", m)
    for m in FAIL:
        print("FAIL", m)
    print(f"\n{len(OK)} passed, {len(FAIL)} failed")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
