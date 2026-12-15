"""The constants and formulas of pool-chlorine-dose, shared by make.py and check.py. Standard library only."""

# CIAAW abridged standard atomic weights 2024 (based on Atomic Weights 2021), read 26 November 2026:
# https://www.ciaaw.org/abridged-atomic-weights.htm
AW = {"H": 1.0080, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Cl": 35.45, "Ca": 40.078}

L_PER_USGAL = 3.785411784   # exact (231 in³)
ML_PER_USFLOZ = 29.5735295625  # exact (1/128 US gal)
G_PER_OZ = 28.349523125     # exact (avoirdupois)


def mw(formula):
    """Molar mass from a dict {element: count}."""
    return sum(AW[el] * n for el, n in formula.items())


CL2 = mw({"Cl": 2})
COMPOUNDS = {
    # active compound: (formula, Cl2 equivalents of available chlorine per formula unit)
    # Available chlorine = the chlorine equivalent in oxidising power: each OCl⁻ or N–Cl group takes 2 electrons, like one Cl2.
    "NaOCl": ({"Na": 1, "O": 1, "Cl": 1}, 1),
    "Ca(OCl)2": ({"Ca": 1, "O": 2, "Cl": 2}, 2),
    "NaCl2(C3N3O3)·2H2O": ({"Na": 1, "Cl": 2, "C": 3, "N": 3, "O": 5, "H": 4}, 2),
    "C3Cl3N3O3": ({"C": 3, "Cl": 3, "N": 3, "O": 3}, 3),
}
STABILIZED = {"NaCl2(C3N3O3)·2H2O", "C3Cl3N3O3"}  # chloroisocyanurates: one cyanurate per formula unit
CYA = mw({"C": 3, "H": 3, "N": 3, "O": 3})        # cyanuric acid, the stabilizer as tested
CACO3 = mw({"Ca": 1, "C": 1, "O": 3})               # calcium hardness is reported as CaCO3

# Specific gravity (60 °F) of sodium hypochlorite solutions against weight % NaOCl: OxyChem, Sodium Hypochlorite
# Handbook, Table 2 "Materials for Making 1000 Gallons of Bleach Solution" (page 9 of 20), the rows from 5.0 to 8.0 wt %
# available chlorine. Read 26 November 2026 at
# https://www.forceflowscales.com/downloads/chemical-safety/hypochlorite/Hypo_Handbook_Oxy_Chem.pdf
OXY_TABLE2 = [(5.25, 1.075), (5.51, 1.079), (5.78, 1.083), (6.04, 1.088), (6.30, 1.092), (7.35, 1.109), (8.40, 1.126)]

# The fit the site and the app used before (no source): SG = 1.0174 + 0.01003 × wt %.
def old_fit_sg(pct):
    return 1.0174 + 0.01003 * pct


def bleach_sg(pct):
    """Specific gravity of bleach labelled [pct] wt % NaOCl: straight-line interpolation in OXY_TABLE2."""
    pts = OXY_TABLE2
    if not pts[0][0] <= pct <= pts[-1][0]:
        raise ValueError(f"{pct} wt % NaOCl is outside the table rows used ({pts[0][0]}–{pts[-1][0]})")
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= pct <= x1:
            return y0 + (y1 - y0) * (pct - x0) / (x1 - x0)


def avcl_share(compound):
    """Available chlorine of the pure compound, as a share of its mass (Cl2 basis)."""
    formula, eq = COMPOUNDS[compound]
    return eq * CL2 / mw(formula)


# id, product, compound, label strength, basis
PRODUCTS = [
    ("liquid10", "Liquid chlorine 10 %", "NaOCl", 10.0, "trade"),
    ("liquid125", "Liquid chlorine 12.5 %", "NaOCl", 12.5, "trade"),
    ("bleach6", "Bleach 6 %", "NaOCl", 6.0, "wt_naocl"),
    ("bleach825", "Bleach 8.25 %", "NaOCl", 8.25, "wt_naocl"),
    ("calhypo65", "Cal-hypo 65 %", "Ca(OCl)2", 65.0, "wt_avcl"),
    ("calhypo73", "Cal-hypo 73 %", "Ca(OCl)2", 73.0, "wt_avcl"),
    ("dichlor", "Dichlor 56 %", "NaCl2(C3N3O3)·2H2O", 56.0, "wt_avcl"),
    ("trichlor", "Trichlor 90 %", "C3Cl3N3O3", 90.0, "wt_avcl"),
]
BASIS = {
    "trade": "trade % = g of available chlorine per 100 mL",
    "wt_naocl": "weight % NaOCl",
    "wt_avcl": "weight % available chlorine",
}


def row(pid, name, compound, strength, basis):
    """Every value of one product, unrounded."""
    sg = gpl = None
    if basis == "trade":
        gpl = strength * 10
    elif basis == "wt_naocl":
        sg = bleach_sg(strength)
        # wt % available chlorine = wt % NaOCl × Cl2 / NaOCl; g/L = wt % × 10 × SG (OxyChem, page 5)
        gpl = strength * CL2 / mw(COMPOUNDS["NaOCl"][0]) * 10 * sg
    liquid = gpl is not None
    share = None if liquid else strength / 100
    # 1 ppm free chlorine (mg/L as Cl2) in 1 m³ = 1 g of available chlorine
    per_m3 = 1000 / gpl if liquid else 1 / share          # mL or g
    grams_10k = L_PER_USGAL * 10000 / 1000                # g of Cl2 for 1 ppm in 10,000 US gal
    us = grams_10k / gpl * 1000 / ML_PER_USFLOZ if liquid else grams_10k / share / G_PER_OZ
    formula, eq = COMPOUNDS[compound]
    cya = CYA / (eq * CL2) if compound in STABILIZED else 0.0
    ch = CACO3 / (eq * CL2) if compound == "Ca(OCl)2" else 0.0
    return {
        "product_id": pid, "product": name, "form": "liquid" if liquid else "solid", "active_compound": compound,
        "label_strength_pct": strength, "strength_basis": BASIS[basis],
        "specific_gravity": sg, "available_chlorine_g_per_l": gpl,
        "available_chlorine_wt_pct": (gpl / (10 * sg) if sg else None) if liquid else strength,
        "pure_compound_available_chlorine_pct": avcl_share(compound) * 100,
        "dose_per_10000_usgal": us, "dose_unit_us": "US fl oz" if liquid else "oz (weight)",
        "dose_per_m3": per_m3, "dose_per_10_m3": per_m3 * 10, "dose_unit_metric": "mL" if liquid else "g",
        "cya_ppm_per_ppm_fc": cya, "calcium_hardness_ppm_per_ppm_fc": ch,
    }


ROUND = {"specific_gravity": 4, "available_chlorine_g_per_l": 2, "available_chlorine_wt_pct": 3,
         "pure_compound_available_chlorine_pct": 2, "dose_per_10000_usgal": 3, "dose_per_m3": 4, "dose_per_10_m3": 3,
         "cya_ppm_per_ppm_fc": 4, "calcium_hardness_ppm_per_ppm_fc": 4}
