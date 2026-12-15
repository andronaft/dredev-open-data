"""Value checks for pool-chlorine-dose (see validate.py). Recomputes every number here, without chem.py or make.py."""
import os
import re
from html.parser import HTMLParser

# CIAAW 2024 abridged standard atomic weights
H, C, N, O, NA, CL, CA = 1.0080, 12.011, 14.007, 15.999, 22.990, 35.45, 40.078
CL2 = 2 * CL
NAOCL = NA + O + CL
CYA = 3 * (C + H + N + O)
CACO3 = CA + C + 3 * O
PURE = {"NaOCl": CL2 / NAOCL, "Ca(OCl)2": 2 * CL2 / (CA + 2 * (O + CL)),
        "NaCl2(C3N3O3)·2H2O": 2 * CL2 / (NA + 2 * CL + 3 * (C + N + O) + 2 * (2 * H + O)),
        "C3Cl3N3O3": 3 * CL2 / (3 * (C + CL + N + O))}
# OxyChem Sodium Hypochlorite Handbook, Table 2: (wt % NaOCl, specific gravity at 60 °F)
OXY = [(5.25, 1.075), (5.51, 1.079), (5.78, 1.083), (6.04, 1.088), (6.30, 1.092), (7.35, 1.109), (8.40, 1.126)]
G_10K = 10000 * 231 * 2.54 ** 3 / 1000 / 1000   # g of Cl2 for 1 ppm in 10,000 US gal (231 in³ per gallon)
FLOZ = 231 * 2.54 ** 3 / 128                     # mL
OZ = 453.59237 / 16                              # g


def f(v):
    return float(v) if v != "" else None


def sg_at(pct):
    for (x0, y0), (x1, y1) in zip(OXY, OXY[1:]):
        if x0 <= pct <= x1:
            return y0 + (y1 - y0) * (pct - x0) / (x1 - x0)


def near(a, b, rel=0.0005):
    return a is not None and abs(a - b) <= rel * abs(b) + 1e-9


def checks(rows):
    out = [(len(rows) == 8 and len({r["product_id"] for r in rows}) == 8, "8 products, unique ids")]
    bad = []
    for r in rows:
        pid, pct = r["product_id"], float(r["label_strength_pct"])
        liquid = r["form"] == "liquid"
        if r["strength_basis"].startswith("trade"):
            gpl = pct * 10
            ok = r["specific_gravity"] == "" and r["available_chlorine_wt_pct"] == ""
        elif r["strength_basis"] == "weight % NaOCl":
            sg = sg_at(pct)
            gpl = pct * CL2 / NAOCL * 10 * sg
            ok = near(f(r["specific_gravity"]), sg, 0.0001) and near(f(r["available_chlorine_wt_pct"]), pct * CL2 / NAOCL)
        else:
            gpl = None
            ok = not liquid and r["available_chlorine_g_per_l"] == "" and float(r["available_chlorine_wt_pct"]) == pct
        if liquid:
            ok &= near(f(r["available_chlorine_g_per_l"]), gpl)
            us, m3 = G_10K / gpl * 1000 / FLOZ, 1000 / gpl
            ok &= r["dose_unit_us"] == "US fl oz" and r["dose_unit_metric"] == "mL"
        else:
            us, m3 = G_10K / (pct / 100) / OZ, 100 / pct
            ok &= r["dose_unit_us"] == "oz (weight)" and r["dose_unit_metric"] == "g"
        ok &= near(float(r["dose_per_10000_usgal"]), us) and near(float(r["dose_per_m3"]), m3) and near(float(r["dose_per_10_m3"]), 10 * m3)
        comp = r["active_compound"]
        ok &= near(float(r["pure_compound_available_chlorine_pct"]), PURE[comp] * 100, 0.0002)
        eq = {"NaOCl": 1, "Ca(OCl)2": 2, "NaCl2(C3N3O3)·2H2O": 2, "C3Cl3N3O3": 3}[comp]
        cya = CYA / (eq * CL2) if "C3N3O3" in comp or comp == "C3Cl3N3O3" else 0
        ch = CACO3 / (eq * CL2) if comp == "Ca(OCl)2" else 0
        ok &= near(float(r["cya_ppm_per_ppm_fc"]), cya, 0.0002) and near(float(r["calcium_hardness_ppm_per_ppm_fc"]), ch, 0.0002)
        if not ok:
            bad.append(pid)
    out.append((not bad, f"g/L, densities, doses (US and metric), pure-compound available chlorine, CYA and calcium recomputed ({bad or 'all ok'})"))
    by = {r["product_id"]: r for r in rows}
    # Independent reference points: 1 ppm in 10,000 US gal = 37.854 g Cl2, so 10 % liquid = 378.5 mL = 12.80 fl oz;
    # OxyChem's own example: 5.25 wt % NaOCl = 5.0 wt % available chlorine at SG 1.075 = 53.7 g/L (Table 2).
    out.append((abs(float(by["liquid10"]["dose_per_10000_usgal"]) - 12.80) < 0.005, "10 % liquid chlorine: 12.80 fl oz per 10,000 gal per ppm"))
    out.append((abs(5.25 * CL2 / NAOCL * 10 * sg_at(5.25) - 53.7) < 0.15, "OxyChem 5.25 % NaOCl row reproduces 53.7 g/L"))
    out.append((float(by["trichlor"]["cya_ppm_per_ppm_fc"]) < float(by["dichlor"]["cya_ppm_per_ppm_fc"]), "trichlor adds less CYA per ppm than dichlor"))
    return out


class _Tables(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.cell = [], None

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.tables.append([])
        elif tag == "tr" and self.tables:
            self.tables[-1].append([])
        elif tag in ("td", "th"):
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.tables[-1][-1].append("".join(self.cell).strip())
            self.cell = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


PAGE = "pool/how-much-chlorine-to-add.html"
# The bleach rows changed with the sourced density (dredev-tools branch site/od-pool). Until that branch is built into
# my_space, the bleach rows are compared with the page built on that branch when it exists.
BRANCH_SITE = os.path.expanduser("~/Desktop/mobile_sub_app/devtoolss/dredev-tools-od-pool/site")


def _table(site_dir):
    p = _Tables()
    p.feed(open(os.path.join(site_dir, PAGE), encoding="utf-8").read())
    return {row[0]: row for row in p.tables[0][1:]}


def _compare(rows, table):
    bad = []
    for r in rows:
        s = table.get(r["product"])
        if not s:
            bad.append(f"{r['product']} missing")
            continue
        amt = float(re.match(r"[\d.]+", s[1]).group())
        mine = round(float(r["dose_per_10000_usgal"]), 1)
        cya, ch = float(r["cya_ppm_per_ppm_fc"]), float(r["calcium_hardness_ppm_per_ppm_fc"])
        side = f"+{cya:.1f} ppm stabilizer (CYA)" if cya else f"+{ch:.1f} ppm calcium hardness" if ch else "salt only"
        if amt != mine or s[2] != side:
            bad.append(f"{r['product']}: site={s[1:]} data={[mine, side]}")
    return bad


def site_checks(rows, site_dir):
    out = []
    main = _table(site_dir)
    non_bleach = [r for r in rows if not r["product_id"].startswith("bleach")]
    bad = _compare(non_bleach, main)
    out.append((not bad, f"{PAGE}: amount and side effect of 6 non-bleach products = site table" + (": " + "; ".join(bad) if bad else "")))
    bleach = [r for r in rows if r["product_id"].startswith("bleach")]
    where = site_dir
    if _compare(bleach, main) and os.path.isfile(os.path.join(BRANCH_SITE, PAGE)):
        where = BRANCH_SITE
    bad = _compare(bleach, _table(where))
    out.append((not bad, f"{PAGE}: bleach 6 % and 8.25 % = table in {where}" + (": " + "; ".join(bad) if bad else "")))
    return out
