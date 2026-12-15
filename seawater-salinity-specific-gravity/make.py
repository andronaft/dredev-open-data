#!/usr/bin/env python3
"""Writes data/seawater-salinity-specific-gravity.csv and .json: density and specific gravity of seawater for
salinity 0–45 ppt (step 0.5), from the one-atmosphere international equation of state of seawater (EOS-80; Millero
and Poisson 1981), with the coefficients exactly as the TankLog app uses them (tanklog-app lib/calc/dosing.dart,
class Seawater). Standard library only; reads nothing.
"""
import csv
import json
import os

DS = "seawater-salinity-specific-gravity"
SALINITIES = [i / 2 for i in range(91)]
T60F = (60 - 32) * 5 / 9  # 15.556 °C
COLS = ["salinity_ppt", "density_25c_kg_m3", "sg_25_25", "sg_20_20", "sg_60_60f", "salt_g_per_l"]


def pure_water(t):
    """Density of pure water (SMOW), kg/m³, t in °C (Bigg 1967, as adopted in EOS-80)."""
    return (999.842594 + 6.793952e-2 * t - 9.095290e-3 * t ** 2 + 1.001685e-4 * t ** 3
            - 1.120083e-6 * t ** 4 + 6.536332e-9 * t ** 5)


def density(s, t):
    """EOS-80 one-atmosphere density, kg/m³: practical salinity s, temperature t in °C."""
    a = 8.24493e-1 - 4.0899e-3 * t + 7.6438e-5 * t ** 2 - 8.2467e-7 * t ** 3 + 5.3875e-9 * t ** 4
    b = -5.72466e-3 + 1.0227e-4 * t - 1.6546e-6 * t ** 2
    c = 4.8314e-4
    return pure_water(t) + a * s + b * s ** 1.5 + c * s ** 2


def sg(s, t):
    return density(s, t) / pure_water(t)


def rows():
    out = []
    for s in SALINITIES:
        out.append({"salinity_ppt": s, "density_25c_kg_m3": round(density(s, 25), 3),
                    "sg_25_25": round(sg(s, 25), 5), "sg_20_20": round(sg(s, 20), 5), "sg_60_60f": round(sg(s, T60F), 5),
                    "salt_g_per_l": round(s * density(s, 25) / 1000, 2)})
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
            "equation": "F. J. Millero and A. Poisson (1981), International one-atmosphere equation of state of seawater, "
                        "Deep-Sea Research 28A, 625–629, https://doi.org/10.1016/0198-0149(81)90122-9",
            "eos80": "UNESCO (1981), Background papers and supporting data on the International Equation of State of "
                     "Seawater 1980, Unesco Technical Papers in Marine Science 36; N. P. Fofonoff and R. C. Millard (1983), "
                     "Algorithms for computation of fundamental properties of seawater, Unesco Technical Papers in Marine "
                     "Science 44, https://repository.oceanbestpractices.org/handle/11329/109",
            "app": "TankLog, lib/calc/dosing.dart (class Seawater) and test/calc_test.dart (check values)",
        },
        "constants": {"specific_gravity": "SG t/t = ρ(S, t) / ρ(0, t)", "t_60f_c": round(T60F, 4),
                      "salt_g_per_l": "S × ρ(S, 25 °C) / 1000"},
        "rows": [{c: r[c] for c in COLS} for r in data],
    }
    with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
