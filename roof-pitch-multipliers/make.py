#!/usr/bin/env python3
"""Writes data/roof-pitch-multipliers.{csv,json}: roof pitch 1/12 to 24/12, computed from right-triangle geometry.

The same formulas as RoofCalc (roofcalc-app lib/feature/roof.dart, Pitch.factor / Pitch.hipFactor) and the
dredev-tools site build (calc_math.py pitch_factor, hip_factor, pitch_degrees). Standard library only.
"""
import csv
import json
import math
import os

DS = "roof-pitch-multipliers"
HERE = os.path.dirname(os.path.abspath(__file__))
SPEC = json.load(open(os.path.join(HERE, "spec.json"), encoding="utf-8"))
COLS = [c[0] for c in SPEC["columns"]]
RISES = range(1, 25)


def row(rise):
    return {
        "pitch": f"{rise}/12",
        "rise_in": rise,
        "run_in": 12,
        "angle_deg": round(math.degrees(math.atan(rise / 12)), 4),
        "grade_pct": round(rise / 12 * 100, 2),
        "slope_factor": round(math.sqrt(144 + rise * rise) / 12, 5),
        "hip_valley_factor": round(math.sqrt(288 + rise * rise) / 12, 5),
        "common_rafter_in_per_ft_run": round(math.sqrt(144 + rise * rise), 4),
        "hip_rafter_in_per_ft_run": round(math.sqrt(288 + rise * rise), 4),
    }


def main():
    rows = [row(r) for r in RISES]
    out = os.path.join(HERE, "data")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, f"{DS}.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    meta = {"title": SPEC["title"], "version": SPEC["version"], "license": "CC-BY-4.0", "url": SPEC["page"],
            "sources": {"formulas": "right-triangle geometry: slope factor = √(12² + rise²) ÷ 12, "
                                    "hip/valley factor = √(2 × 12² + rise²) ÷ 12, angle = atan(rise ÷ 12)",
                        "same_as": "RoofCalc app (roof.dart Pitch.factor, Pitch.hipFactor) and dredev-tools calc_math.py"},
            "rows": rows}
    with open(os.path.join(out, f"{DS}.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main()
