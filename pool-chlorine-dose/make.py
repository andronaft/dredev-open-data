#!/usr/bin/env python3
"""Writes data/pool-chlorine-dose.csv and .json. Everything is computed from chem.py; nothing is read from elsewhere.

    cd pool-chlorine-dose && python3 make.py
"""
import csv
import json
import os

import chem

DS = "pool-chlorine-dose"
SPEC = json.load(open("spec.json", encoding="utf-8"))
COLS = [c[0] for c in SPEC["columns"]]


def rounded(r):
    return {k: (round(v, chem.ROUND[k]) if isinstance(v, float) and k in chem.ROUND else v) for k, v in r.items()}


rows = [rounded(chem.row(*p)) for p in chem.PRODUCTS]
assert all(list(r) == COLS for r in rows), "chem.row keys must equal spec.json columns"
os.makedirs("data", exist_ok=True)
with open(f"data/{DS}.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(COLS)
    for r in rows:
        w.writerow(["" if r[c] is None else r[c] for c in COLS])
doc = {
    "title": SPEC["title"], "version": SPEC["version"], "license": "CC-BY-4.0", "url": SPEC["page"],
    "sources": {
        "atomic_weights": {"what": "CIAAW abridged standard atomic weights 2024", "url": SPEC["sources"][0],
                           "values": chem.AW, "read": "2026-11-26"},
        "bleach_density": {"what": "OxyChem, Sodium Hypochlorite Handbook, Table 2 (page 9 of 20): specific gravity at 60 °F "
                                   "against weight % NaOCl; rows 5.0–8.0 wt % available chlorine, interpolated linearly",
                           "url": SPEC["sources"][1], "points_wt_pct_naocl_sg": chem.OXY_TABLE2, "read": "2026-11-26"},
        "definitions": {"what": "OxyChem handbook page 5: available chlorine = chlorine equivalent in oxidising power to the "
                                "hypochlorite present; wt % available chlorine = g/L ÷ (10 × SG); trade % = g/L ÷ 10",
                        "url": SPEC["sources"][1]},
    },
    "constants": {"molar_mass_g_per_mol": {"Cl2": round(chem.CL2, 4), "cyanuric_acid": round(chem.CYA, 4),
                                           "CaCO3": round(chem.CACO3, 4),
                                           **{k: round(chem.mw(f), 4) for k, (f, _) in chem.COMPOUNDS.items()}},
                  "litres_per_us_gallon": chem.L_PER_USGAL, "ml_per_us_fl_oz": chem.ML_PER_USFLOZ, "g_per_oz": chem.G_PER_OZ},
    "rows": rows,
}
with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
    json.dump(doc, f, ensure_ascii=False, indent=1)
    f.write("\n")
print(f"{DS}: {len(rows)} rows")
