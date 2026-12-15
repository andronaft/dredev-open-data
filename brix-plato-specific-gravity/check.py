"""Value checks for brix-plato-specific-gravity (called by validate.py): every row recomputed from the formulas, the
Ferment app's unit-test values, and a spot check against the US National Bureau of Standards sucrose table."""

# NBS Circular C457, "Weights per United States gallon and weights per cubic foot of sugar solutions" (Snyder &
# Hammond, 1946; US government work), Table 1, column 6 "Apparent specific gravity 20°/20° C", as printed (pages 3, 5,
# 9, 13, 17 of the circular; read 26 November 2026 at https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular457.pdf).
# Five facts, used only to check the formulas.
NBS_C457 = {0.0: 1.00000, 10.0: 1.04003, 20.0: 1.08297, 30.0: 1.12913, 40.0: 1.17874}


def to_sg(d):
    return 1 + d / (258.6 - (d / 258.2) * 227.1)


def to_deg(sg):
    return -616.868 + 1111.14 * sg - 630.272 * sg ** 2 + 135.997 * sg ** 3


def checks(rows):
    out = []
    f = lambda r, c: float(r[c])
    out.append(([f(r, "degrees") for r in rows] == [i / 2 for i in range(81)], f"81 rows, 0 to 40 ° in steps of 0.5 (got {len(rows)})"))
    bad = []
    for r in rows:
        d = f(r, "degrees")
        sg = to_sg(d)
        want = {"sg": (sg, 0.000005), "gravity_points": ((sg - 1) * 1000, 0.005), "degrees_back_asbc": (to_deg(sg), 0.005),
                "potential_abv_pct": ((sg - 1) * 131.25, 0.005),
                "potential_abv_hall_pct": (76.08 * (sg - 1) / (1.775 - sg) / 0.794, 0.005)}
        for c, (v, tol) in want.items():
            if abs(f(r, c) - v) > tol + 1e-9:
                bad.append(f"{d:g}: {c} {r[c]} ≠ {v:.6f}")
    out.append((not bad, "every value recomputed from the formulas" + (": " + "; ".join(bad[:5]) if bad else "")))
    by = {f(r, "degrees"): r for r in rows}
    # ferment-app/test/calc_test.dart: degreesToSg(12) = 1.0484 ± 0.0001, degreesToSg(24) = 1.1014 ± 0.0005,
    # abvStandard(1.110, 1.000) = 14.44 ± 0.01; sgToDegrees(1.050) = 12.39 ± 0.02, sgToDegrees(1.100) = 23.8 ± 0.1
    out.append((abs(f(by[12.0], "sg") - 1.0484) <= 0.0001 and abs(f(by[24.0], "sg") - 1.1014) <= 0.0005
                and abs(to_deg(1.050) - 12.39) <= 0.02 and abs(to_deg(1.100) - 23.8) <= 0.1
                and abs((1.110 - 1.0) * 131.25 - 14.44) <= 0.01,
                "formulas match the Ferment app's unit tests (12 ° → 1.0484, 24 ° → 1.1014, 1.050 → 12.39 °P)"))
    worst = max(abs(f(r, "degrees_back_asbc") - f(r, "degrees")) for r in rows)
    out.append((worst <= 0.06, f"round trip Lyons → ASBC stays within 0.06 ° from 0 to 40 ° (worst {worst:.3f})"))
    sg_gap = {b: f(by[b], "sg") - v for b, v in NBS_C457.items()}
    deg_gap = {b: to_deg(v) - b for b, v in NBS_C457.items()}
    out.append((all(abs(g) <= 0.00001 for b, g in sg_gap.items() if b <= 10) and all(abs(g) <= 0.00035 for g in sg_gap.values()),
                "sg vs NBS Circular C457 apparent SG 20/20 °C: equal to 5 decimals up to 10 °Bx, within 0.00035 to 40 °Bx ("
                + ", ".join(f"{b:g}: {g:+.5f}" for b, g in sg_gap.items()) + ")"))
    out.append((all(abs(g) <= 0.03 for b, g in deg_gap.items() if b <= 30) and abs(deg_gap[40.0]) <= 0.15,
                "ASBC polynomial on the NBS C457 SG gives the Brix back within 0.03 ° to 30 °Bx and 0.15 ° at 40 °Bx ("
                + ", ".join(f"{b:g}: {g:+.3f}" for b, g in deg_gap.items()) + ")"))
    return out
