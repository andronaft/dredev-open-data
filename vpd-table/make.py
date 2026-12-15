#!/usr/bin/env python3
"""Writes data/vpd-table.csv and data/vpd-table.json: saturation vapour pressure, actual vapour pressure, VPD and
dew point for air at 15–35 °C (step 1) and 30–90 % relative humidity (step 5), computed with FAO-56 Eq. 11 exactly as
the GrowLab app does (growlab-app lib/feature/calc.dart: svp, leafVpd, dewPoint). Standard library only; reads nothing.
"""
import csv
import json
import math
import os

DS = "vpd-table"
TEMPS = range(15, 36)
RHS = range(30, 95, 5)
LEAF_OFFSET_C = -2.0  # GrowLab's default "Leaf vs air" (vpd_screen.dart: Remembered.get('vpd_offset', -2))
COLS = ["air_temp_c", "rh_pct", "es_air_kpa", "ea_kpa", "vpd_air_kpa", "leaf_temp_c", "es_leaf_kpa", "vpd_leaf_kpa",
        "dew_point_c"]


def svp(t):
    """FAO-56 Eq. 11: e°(T) = 0.6108 exp(17.27 T / (T + 237.3)), kPa, T in °C."""
    return 0.6108 * math.exp(17.27 * t / (t + 237.3))


def dew_point(ea):
    """Eq. 11 solved for T at e° = ea (FAO-56 Eq. 14 defines the dew point by e°(T_dew) = ea)."""
    x = math.log(ea / 0.6108)
    return 237.3 * x / (17.27 - x)


def rows():
    out = []
    for t in TEMPS:
        for rh in RHS:
            es = svp(t)
            ea = es * rh / 100
            leaf = t + LEAF_OFFSET_C
            es_leaf = svp(leaf)
            out.append({
                "air_temp_c": t, "rh_pct": rh,
                "es_air_kpa": round(es, 3), "ea_kpa": round(ea, 3), "vpd_air_kpa": round(es - ea, 3),
                "leaf_temp_c": round(leaf, 1), "es_leaf_kpa": round(es_leaf, 3), "vpd_leaf_kpa": round(es_leaf - ea, 3),
                "dew_point_c": round(dew_point(ea), 1),
            })
    return out


def main():
    spec = json.load(open("spec.json", encoding="utf-8"))
    data = rows()
    os.makedirs("data", exist_ok=True)
    with open(f"data/{DS}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(COLS)
        for r in data:
            w.writerow([r[c] for c in COLS])
    doc = {
        "title": spec["title"], "version": spec["version"], "license": "CC-BY-4.0", "url": spec["page"],
        "sources": {
            "saturation_vapour_pressure": "FAO Irrigation and Drainage Paper 56 (Allen, Pereira, Raes & Smith, 1998), "
                                          "Chapter 3, Eq. 11: https://www.fao.org/4/x0490e/x0490e07.htm",
            "check_table": "FAO-56 Annex 2, Table 2.3: https://www.fao.org/4/x0490e/x0490e0j.htm (read 2026-11-26)",
            "app": "GrowLab, lib/feature/calc.dart (svp, leafVpd, dewPoint); leaf offset default -2 °C",
        },
        "constants": {"svp_formula": "e°(T) = 0.6108 × exp(17.27 × T / (T + 237.3)) kPa", "leaf_offset_c": LEAF_OFFSET_C},
        "rows": [{c: r[c] for c in COLS} for r in data],
    }
    with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
