#!/usr/bin/env python3
"""Writes data/rebar-sizes-us-eu-canada.{csv,json}: reinforcing bar sizes of the US (ASTM A615/A615M), Europe
(EN 10080) and Canada (CSA G30.18) with area and mass computed from the nominal diameter.

Only the nominal diameters are taken from the standards (as printed in the free tables named in SOURCES); area
(π/4 · d²) and mass (area × 7,850 kg/m³) are computed here. Standard library only.
"""
import csv
import json
import math
import os

DS = "rebar-sizes-us-eu-canada"
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(open(os.path.join(HERE, "spec.json"), encoding="utf-8"))
COLS = [c[0] for c in SPEC["columns"]]

STEEL_KG_M3 = 7850.0
MM_PER_IN = 25.4
LB_PER_KG = 1 / 0.45359237
M_PER_FT = 0.3048

# Where each nominal diameter was read (2026-11-26). "" = the size is in the EN 10080 preferred series but not in a
# free official table we could read; its nominal diameter is its name.
SOURCES = {
    "caltrans-bdd-13.1": "https://dot.ca.gov/-/media/dot-media/programs/engineering/documents/bridgedesigndetails/chapter-12/202509bdd131reinforcement-a11y.pdf",
    "hk-cs2-2012": "https://www.cedd.gov.hk/filemanager/eng/content_77/cs2_2012.pdf",
    "rsic-mosp-2020": "https://rebar.org/",
}

# US inch-pound bars: nominal diameter in inches (ASTM A615/A615M; Caltrans BDD 13.1, Table 13.1.1).
US = [("#3", 0.375), ("#4", 0.500), ("#5", 0.625), ("#6", 0.750), ("#7", 0.875), ("#8", 1.000), ("#9", 1.128),
      ("#10", 1.270), ("#11", 1.410), ("#14", 1.693), ("#18", 2.257)]
# European bars: nominal diameter in mm (EN 10080 preferred series, 6 to 40 mm).
EU = [6, 8, 10, 12, 14, 16, 20, 25, 28, 32, 40]
EU_IN_CS2 = {6, 8, 10, 12, 16, 20, 25, 32, 40}  # sizes printed in Hong Kong CS2:2012, Table 2
# Canadian metric bars: nominal diameter in mm (CSA G30.18; RSIC Manual of Standard Practice 2020, Table 1A).
CA = [("10M", 11.3), ("15M", 16.0), ("20M", 19.5), ("25M", 25.2), ("30M", 29.9), ("35M", 35.7), ("45M", 43.7), ("55M", 56.4)]


def row(system, designation, standard, d_mm, checked):
    area_mm2 = math.pi / 4 * d_mm ** 2
    kg_m = area_mm2 * 1e-6 * STEEL_KG_M3
    return {
        "system": system, "designation": designation, "standard": standard,
        "nominal_diameter_mm": round(d_mm, 3), "nominal_diameter_in": round(d_mm / MM_PER_IN, 4),
        "area_mm2": round(area_mm2, 2), "area_in2": round(area_mm2 / MM_PER_IN ** 2, 4),
        "mass_kg_per_m": round(kg_m, 4), "weight_lb_per_ft": round(kg_m * LB_PER_KG * M_PER_FT, 4),
        "diameter_checked_in": checked,
    }


def rows():
    out = [row("US", b, "ASTM A615/A615M", d_in * MM_PER_IN, "caltrans-bdd-13.1") for b, d_in in US]
    out += [row("EU", f"Ø{d}", "EN 10080", float(d), "hk-cs2-2012" if d in EU_IN_CS2 else "") for d in EU]
    out += [row("CA", b, "CSA G30.18", d, "rsic-mosp-2020") for b, d in CA]
    return out


def main():
    data = rows()
    out = os.path.join(HERE, "data")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, f"{DS}.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(data)
    meta = {"title": SPEC["title"], "version": SPEC["version"], "license": "CC-BY-4.0", "url": SPEC["page"],
            "sources": {"diameter_checked_in": SOURCES, "read": "2026-11-26",
                        "computed": "area = π/4 × d²; mass = area × 7,850 kg/m³; 1 in = 25.4 mm; 1 lb = 0.45359237 kg"},
            "rows": data}
    with open(os.path.join(out, f"{DS}.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
