"""Value checks for vpd-table (called by validate.py): every row recomputed from FAO-56 Eq. 11, and Eq. 11 against
the e° values FAO prints in Annex 2, Table 2.3 and against the GrowLab app's unit tests."""
import math

# FAO-56 Annex 2, Table 2.3 "Saturation vapour pressure (e°(T)) for different temperatures (T)", kPa, as printed
# (https://www.fao.org/4/x0490e/x0490e0j.htm, read 2026-11-26). Facts used only to check the formula.
FAO_TABLE_2_3 = {15: 1.705, 16: 1.818, 17: 1.938, 18: 2.064, 19: 2.197, 20: 2.338, 21: 2.487, 22: 2.644, 23: 2.809,
                 24: 2.984, 25: 3.168, 26: 3.361, 27: 3.565, 28: 3.780, 29: 4.006, 30: 4.243, 31: 4.493, 32: 4.755,
                 33: 5.030, 34: 5.319, 35: 5.623}


def svp(t):
    return 0.6108 * math.exp(17.27 * t / (t + 237.3))


def checks(rows):
    out = []
    f = lambda r, c: float(r[c])
    out.append((len(rows) == 21 * 13, f"273 rows (15–35 °C × 30–90 % RH), got {len(rows)}"))
    grid = {(int(r["air_temp_c"]), int(r["rh_pct"])) for r in rows}
    out.append((grid == {(t, h) for t in range(15, 36) for h in range(30, 95, 5)}, "every temperature × humidity pair once"))
    bad = []
    for r in rows:
        t, rh = f(r, "air_temp_c"), f(r, "rh_pct")
        es, ea, leaf = svp(t), svp(t) * rh / 100, t - 2
        x = math.log(ea / 0.6108)
        want = {"es_air_kpa": es, "ea_kpa": ea, "vpd_air_kpa": es - ea, "leaf_temp_c": leaf, "es_leaf_kpa": svp(leaf),
                "vpd_leaf_kpa": svp(leaf) - ea, "dew_point_c": 237.3 * x / (17.27 - x)}
        for c, v in want.items():
            tol = 0.051 if c in ("dew_point_c", "leaf_temp_c") else 0.0005
            if abs(f(r, c) - v) > tol:
                bad.append(f"{t:g} °C {rh:g} %: {c} {r[c]} ≠ {v:.4f}")
        if abs(svp(237.3 * x / (17.27 - x)) - ea) > 1e-9:
            bad.append(f"{t:g} °C {rh:g} %: e° at the dew point ≠ ea")
    out.append((not bad, "every value recomputed from FAO-56 Eq. 11 (±0.0005 kPa, ±0.05 °C)" + (": " + "; ".join(bad[:5]) if bad else "")))
    es_rows = {int(r["air_temp_c"]): r["es_air_kpa"] for r in rows}
    fao = [t for t, v in FAO_TABLE_2_3.items() if f"{svp(t):.3f}" != f"{v:.3f}" or float(es_rows[t]) != v]
    out.append((not fao, "es_air_kpa equals FAO-56 Annex 2 Table 2.3 at all 21 temperatures, to the printed 3 decimals"
                + (f": differs at {fao}" if fao else "")))
    by = {(int(r["air_temp_c"]), int(r["rh_pct"])): r for r in rows}
    # growlab-app/test/calc_test.dart: leafVpd(25, 25, 50) = 1.584; leafVpd(air 25, leaf 23, 60 %) = 0.908 ± 0.002
    out.append((abs(float(by[25, 50]["vpd_air_kpa"]) - 1.584) <= 0.001 and abs(float(by[25, 60]["vpd_leaf_kpa"]) - 0.908) <= 0.002,
                "matches GrowLab's unit tests (25 °C 50 % → 1.584 kPa; leaf 23 °C at 60 % → 0.908 kPa)"))
    neg = [k for k, r in by.items() if float(r["vpd_leaf_kpa"]) < 0]
    out.append((all(float(by[k]["leaf_temp_c"]) <= float(by[k]["dew_point_c"]) + 0.05 for k in neg),
                f"negative leaf VPD only where the leaf is at or below the dew point ({len(neg)} rows)"))
    return out
