"""Value checks for aquarium-ammonia-fraction (called by validate.py): every row recomputed from the Emerson et al.
(1975) equation, and the equation against the percent-NH3 table of Emerson et al. as US EPA reproduces it, and
against the TankLog app's unit tests."""
import math

# US EPA, Ambient Water Quality Criteria for Ammonia – 1984 (EPA 440/5-85-001, January 1985), p. 3, "Percent NH3
# in aqueous ammonia solutions for 0-30 C and pH 6-10", reproduced from Emerson et al. (1975). Read 2026-11-26 at
# https://19january2021snapshot.epa.gov/sites/static/files/2019-02/documents/ambient-wqc-ammonia-1984.pdf
# (a US government work). Cells as printed, (temp °C, pH): percent NH3. Used only to check the equation.
EPA_1984 = {
    (0, 6.0): 0.00827, (0, 7.0): 0.0826, (0, 8.0): 0.820, (0, 9.0): 7.64,
    (5, 6.0): 0.0125, (5, 7.0): 0.125, (5, 8.0): 1.23, (5, 9.0): 11.1,
    (10, 6.0): 0.0186, (10, 7.0): 0.186, (10, 7.5): 0.586, (10, 8.0): 1.83, (10, 8.5): 5.56, (10, 9.0): 15.7,
    (15, 6.0): 0.0274, (15, 7.0): 0.273, (15, 8.0): 2.67, (15, 9.0): 21.5,
    (20, 6.0): 0.0397, (20, 7.0): 0.396, (20, 7.5): 1.24, (20, 8.0): 3.82, (20, 8.5): 11.2, (20, 9.0): 28.4,
    (25, 6.0): 0.0569, (25, 7.0): 0.566, (25, 7.5): 1.77, (25, 8.0): 5.38, (25, 8.5): 15.3, (25, 9.0): 36.3,
    (28, 7.5): 2.17, (28, 8.5): 18.2,
    (30, 6.0): 0.0805, (30, 7.0): 0.799, (30, 7.5): 2.48, (30, 8.0): 7.46, (30, 8.5): 20.3, (30, 9.0): 44.6,
}


def pka(t):
    return 0.09018 + 2729.92 / (273.2 + t)


def pct(ph, t):
    return 100 / (1 + 10 ** (pka(t) - ph))


def checks(rows):
    out = []
    out.append((len(rows) == 31 * 31, f"961 rows (0–30 °C × pH 6.0–9.0), got {len(rows)}"))
    grid = {(int(r["temp_c"]), r["ph"]) for r in rows}
    want_grid = {(t, f"{6 + i / 10:.1f}") for t in range(31) for i in range(31)}
    out.append((grid == want_grid and len(grid) == len(rows), "every temperature × pH pair once, pH written with one decimal"))
    bad = []
    for r in rows:
        t, ph = int(r["temp_c"]), float(r["ph"])
        if abs(float(r["temp_f"]) - (t * 9 / 5 + 32)) > 0.051:
            bad.append(f"{t} °C: temp_f {r['temp_f']}")
        if abs(float(r["pka"]) - pka(t)) > 0.00005:
            bad.append(f"{t} °C: pka {r['pka']} ≠ {pka(t):.5f}")
        v = pct(ph, t)
        if float(r["nh3_pct"]) != float(f"{v:.4g}"):
            bad.append(f"{t} °C pH {ph}: nh3_pct {r['nh3_pct']} ≠ {v:.4g}")
    out.append((not bad, "every value recomputed from the Emerson et al. equation (pKa to 4 decimals, NH3 % to 4 significant figures)"
                + (": " + "; ".join(bad[:5]) if bad else "")))
    by = {(int(r["temp_c"]), round(float(r["ph"]), 1)): float(r["nh3_pct"]) for r in rows}
    off = []
    for (t, ph), printed in EPA_1984.items():
        # The table prints 3 significant figures: allow one unit in the last printed place.
        unit = 10 ** (math.floor(math.log10(printed)) - 2)
        if abs(by[t, ph] - printed) > unit * 1.0001:
            off.append(f"{t} °C pH {ph}: {by[t, ph]} vs printed {printed}")
    out.append((not off, f"{len(EPA_1984)} cells of the Emerson et al. table (EPA 1984, p. 3) reproduced within one unit of the last printed digit"
                + (": " + "; ".join(off) if off else "")))
    worst = max(abs(by[k] - v) / v for k, v in EPA_1984.items())
    out.append((worst < 0.0045, f"largest relative gap to the printed table {worst * 100:.2f} % (rounding of a 3-figure table)"))
    # tanklog-app/test/calc_test.dart: 25 °C pH 7 → 0.56 % ± 0.01; pH 8 → 5.37 % ± 0.03; 20 °C pH 7 → 0.40 % ± 0.01
    out.append((abs(by[25, 7.0] - 0.56) <= 0.01 and abs(by[25, 8.0] - 5.37) <= 0.03 and abs(by[20, 7.0] - 0.40) <= 0.01,
                "matches TankLog's unit tests (25 °C: pH 7 → 0.56 %, pH 8 → 5.37 %; 20 °C pH 7 → 0.40 %)"))
    # TankLog writes T = t + 273.15 (kelvin) where EPA prints 273.2 + t: the gap is below the printed table's rounding.
    gap = max(abs(100 / (1 + 10 ** (0.09018 + 2729.92 / (t + 273.15) - ph)) - pct(ph, t)) / pct(ph, t) for t in range(31) for ph in (6.0, 9.0))
    out.append((gap < 0.005, f"TankLog's 273.15 instead of 273.2 changes NH3 % by at most {gap * 100:.2f} % (relative)"))
    mono = all(by[t, round(6 + i / 10, 1)] < by[t, round(6.1 + i / 10, 1)] for t in range(31) for i in range(30)) and \
        all(by[t, ph] < by[t + 1, ph] for t in range(30) for ph in (6.0, 7.0, 8.0, 9.0))
    out.append((mono, "NH3 % rises with pH and with temperature"))
    return out
