"""Value checks for seawater-salinity-specific-gravity (called by validate.py): every row recomputed from the EOS-80
one-atmosphere equation, written out again here, and the equation against the UNESCO check values that the TankLog
app's unit tests pin (tanklog-app test/calc_test.dart)."""

# One-atmosphere density check values of EOS-80 (UNESCO 1981), kg/m³, (S, t °C): value. TankLog's tests hold its
# implementation to these within 0.00001.
UNESCO = {(0, 5): 999.96675, (0, 25): 997.04796, (35, 5): 1027.67547, (35, 25): 1023.34306}
T60F = (60 - 32) * 5 / 9


def rho_w(t):
    return 999.842594 + t * (6.793952e-2 + t * (-9.095290e-3 + t * (1.001685e-4 + t * (-1.120083e-6 + t * 6.536332e-9))))


def rho(s, t):
    a = 8.24493e-1 + t * (-4.0899e-3 + t * (7.6438e-5 + t * (-8.2467e-7 + t * 5.3875e-9)))
    b = -5.72466e-3 + t * (1.0227e-4 - t * 1.6546e-6)
    return rho_w(t) + a * s + b * s * s ** 0.5 + 4.8314e-4 * s * s


def salinity_from_sg(sg, t=25.0):
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rho(mid, t) / rho_w(t) < sg else (lo, mid)
    return (lo + hi) / 2


def checks(rows):
    out = []
    f = lambda r, c: float(r[c])
    out.append((len(rows) == 91 and [f(r, "salinity_ppt") for r in rows] == [i / 2 for i in range(91)],
                f"91 rows, salinity 0 to 45 ppt in steps of 0.5 (got {len(rows)})"))
    out.append((all(abs(rho(s, t) - v) <= 0.000005 for (s, t), v in UNESCO.items()),
                "the equation reproduces the four UNESCO check values to 0.00001 kg/m³ (999.96675, 997.04796, 1027.67547, 1023.34306)"))
    bad = []
    for r in rows:
        s = f(r, "salinity_ppt")
        want = {"density_25c_kg_m3": (rho(s, 25), 0.0005), "sg_25_25": (rho(s, 25) / rho_w(25), 0.000005),
                "sg_20_20": (rho(s, 20) / rho_w(20), 0.000005), "sg_60_60f": (rho(s, T60F) / rho_w(T60F), 0.000005),
                "salt_g_per_l": (s * rho(s, 25) / 1000, 0.005)}
        for c, (v, tol) in want.items():
            if abs(f(r, c) - v) > tol * 1.0001:
                bad.append(f"S {s}: {c} {r[c]} ≠ {v:.6f}")
    out.append((not bad, "every value recomputed from EOS-80 (density ±0.0005 kg/m³, SG ±0.000005, salt ±0.005 g/L)"
                + (": " + "; ".join(bad[:5]) if bad else "")))
    by = {f(r, "salinity_ppt"): r for r in rows}
    out.append((by[0.0]["sg_25_25"] == "1.0" and by[0.0]["sg_20_20"] == "1.0" and by[0.0]["sg_60_60f"] == "1.0",
                "pure water (S = 0) is SG 1 on every scale"))
    # tanklog-app/test/calc_test.dart: sgFromSalinity(35) = 1.02637; salinityFromSg(1.025) = 33.2 ± 0.1;
    # saltGrams(35 ppt, 100 L) = 3581.7 g
    out.append((by[35.0]["sg_25_25"] == "1.02637" and abs(salinity_from_sg(1.025) - 33.2) <= 0.1
                and abs(f(by[35.0], "salt_g_per_l") * 100 - 3581.7) <= 0.5,
                "matches TankLog's unit tests (35 ppt → SG 1.02637; SG 1.025 → 33.2 ppt; 35 ppt × 100 L → 3,581.7 g of salts)"))
    cols = ("density_25c_kg_m3", "sg_25_25", "sg_20_20", "sg_60_60f", "salt_g_per_l")
    out.append((all(f(a, c) < f(b, c) for a, b in zip(rows, rows[1:]) for c in cols),
                "every column rises with salinity"))
    out.append((all(f(r, "sg_60_60f") >= f(r, "sg_20_20") >= f(r, "sg_25_25") for r in rows)
                and all(f(r, "sg_60_60f") > f(r, "sg_20_20") > f(r, "sg_25_25") for r in rows if f(r, "salinity_ppt") >= 5),
                "at the same salinity SG 60/60 °F ≥ 20/20 °C ≥ 25/25 °C (strictly from 5 ppt up)"))
    return out
