#!/usr/bin/env python3
"""Writes data/brix-plato-specific-gravity.csv and .json: degrees Brix / Plato 0–40 (step 0.5) to specific gravity,
gravity points, the ASBC polynomial back to degrees, and the potential alcohol if the must ferments to 1.000, with the
formulas of the Ferment app (ferment-app lib/calc/gravity.dart: degreesToSg, sgToDegrees, abvStandard, abvAlternate).
Standard library only; reads nothing.
"""
import csv
import json
import os

DS = "brix-plato-specific-gravity"
COLS = ["degrees", "sg", "gravity_points", "degrees_back_asbc", "potential_abv_pct", "potential_abv_hall_pct"]


def degrees_to_sg(d):
    """°Brix or °Plato to SG: the equation Brewer's Friend publishes as the Lyons equation (Ferment: degreesToSg)."""
    return 1 + d / (258.6 - (d / 258.2) * 227.1)


def sg_to_degrees(sg):
    """SG to °Plato, ASBC polynomial (Ferment: sgToDegrees; the app uses it for Brix too)."""
    return -616.868 + 1111.14 * sg - 630.272 * sg ** 2 + 135.997 * sg ** 3


def abv_standard(og, fg=1.0):
    return (og - fg) * 131.25


def abv_hall(og, fg=1.0):
    return (76.08 * (og - fg) / (1.775 - og)) * (fg / 0.794)


def rows():
    out = []
    for i in range(0, 81):
        d = i / 2
        sg = degrees_to_sg(d)
        out.append({"degrees": d, "sg": round(sg, 5), "gravity_points": round((sg - 1) * 1000, 2),
                    "degrees_back_asbc": round(sg_to_degrees(sg), 2) + 0.0, "potential_abv_pct": round(abv_standard(sg), 2),
                    "potential_abv_hall_pct": round(abv_hall(sg), 2)})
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
            "degrees_to_sg": "SG = 1 + °P / (258.6 − (°P / 258.2 × 227.1)), published by Brewer's Friend as the Lyons "
                             "equation: https://www.brewersfriend.com/brix-converter/",
            "sg_to_degrees": "°P = −616.868 + 1111.14 SG − 630.272 SG² + 135.997 SG³ (ASBC polynomial), as published by "
                             "Brewer's Friend: https://www.brewersfriend.com/plato-to-sg-conversion-chart/",
            "abv_standard": "ABV = (OG − FG) × 131.25: https://www.brewersfriend.com/2011/06/16/alcohol-by-volume-calculator-updated/",
            "abv_hall": "ABV = 76.08 (OG − FG) / (1.775 − OG) × FG / 0.794, Michael L. Hall, Zymurgy, Summer 1995",
            "check_table": "NBS Circular C457 (Snyder & Hammond, 1946), Table 1, apparent specific gravity 20°/20 °C: "
                           "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular457.pdf",
            "app": "Ferment, lib/calc/gravity.dart",
        },
        "rows": [{c: r[c] for c in COLS} for r in data],
    }
    with open(f"data/{DS}.json", "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
