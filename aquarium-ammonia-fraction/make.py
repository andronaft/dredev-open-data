#!/usr/bin/env python3
"""Writes data/aquarium-ammonia-fraction.csv and .json: the share of total ammonia present as un-ionized NH3 for
pH 6.0–9.0 (step 0.1) and 0–30 °C (step 1), with the equation of Emerson et al. (1975) as US EPA prints it:
pKa = 0.09018 + 2729.92 / (273.2 + t). This form reproduces the Emerson et al. table EPA reproduces (see check.py);
the TankLog app (lib/calc/dosing.dart, class Ammonia) writes 273.15, which moves NH3 % by at most 0.42 % of itself.
Standard library only; reads nothing.
"""
import csv
import json
import os

DS = "aquarium-ammonia-fraction"
TEMPS = range(0, 31)
PHS = [round(6.0 + i / 10, 1) for i in range(31)]
COLS = ["temp_c", "temp_f", "ph", "pka", "nh3_pct"]


def pka(t):
    """Emerson et al. (1975) as printed by US EPA (1999, Eq. 3; 2013, p. 7): pKa = 0.09018 + 2729.92 / (273.2 + t)."""
    return 0.09018 + 2729.92 / (273.2 + t)


def nh3_fraction(ph, t):
    return 1 / (1 + 10 ** (pka(t) - ph))


def sig(x, n=4):
    return float(f"{x:.{n}g}")


def rows():
    return [{"temp_c": t, "temp_f": round(t * 9 / 5 + 32, 1), "ph": ph, "pka": round(pka(t), 4),
             "nh3_pct": sig(100 * nh3_fraction(ph, t))} for t in TEMPS for ph in PHS]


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
            "equation": "K. Emerson, R. C. Russo, R. E. Lund and R. V. Thurston (1975), Aqueous ammonia equilibrium "
                        "calculations: effect of pH and temperature, J. Fish. Res. Board Can. 32, 2379–2383, "
                        "https://doi.org/10.1139/f75-274",
            "epa_2013": "US EPA (2013), Aquatic Life Ambient Water Quality Criteria for Ammonia – Freshwater, "
                        "EPA-822-R-13-001, p. 7 (pKa = 0.09018 + 2729.92 / (273.2 + T)), read 2026-11-26",
            "epa_1999": "US EPA (1999), 1999 Update of Ambient Water Quality Criteria for Ammonia, EPA-822-R-99-014, "
                        "p. 2, Eqs. 3–4, read 2026-11-26",
            "check_table": "US EPA (1985), Ambient Water Quality Criteria for Ammonia – 1984, EPA 440/5-85-001, p. 3: "
                           "percent NH3 table reproduced from Emerson et al. (1975), read 2026-11-26",
            "app": "TankLog, lib/calc/dosing.dart (class Ammonia), which uses 273.15 instead of 273.2 (≤ 0.42 % relative difference)",
        },
        "constants": {"pka_formula": "pKa = 0.09018 + 2729.92 / (273.2 + t_C)",
                      "nh3_pct_formula": "100 / (1 + 10^(pKa − pH))"},
        "rows": [{c: r[c] for c in COLS} for r in data],
    }
    with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
