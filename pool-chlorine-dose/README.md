# Pool chlorine dose per 1 ppm: liquid chlorine, bleach, cal-hypo, dichlor and trichlor

How much of each common pool chlorine product raises free chlorine (FC) by 1 ppm, per 10,000 US gallons, per m³ and
per 10 m³, and how much stabilizer (cyanuric acid, CYA) or calcium hardness each 1 ppm of chlorine leaves in the water.
Eight products: liquid chlorine 10 % and 12.5 %, household bleach 6 % and 8.25 %, cal-hypo 65 % and 73 %, dichlor 56 %
and trichlor 90 %. It is the table behind the
[pool chlorine calculator](https://zhukovskyi.space/calculators/pool/how-much-chlorine-to-add.html) on zhukovskyi.space
and the PoolPro app.

Every number is computed by stoichiometry from standard atomic weights and the definition of available chlorine; the
only measured input is the density of bleach, taken from a manufacturer's handbook.

## Files

| File | What it is |
|---|---|
| `data/pool-chlorine-dose.csv` | 8 rows, one per product |
| `data/pool-chlorine-dose.json` | The same rows, plus the constants, molar masses and the density points used |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `product_id` | – | Short id, the same as the calculator uses (`liquid10`, `bleach6`, `calhypo65` …). |
| `product` | – | Product as sold, with its common label strength. |
| `form` | – | `liquid` or `solid`. |
| `active_compound` | – | NaOCl; Ca(OCl)2; NaCl2(C3N3O3)·2H2O (sodium dichloroisocyanurate dihydrate); C3Cl3N3O3 (trichloroisocyanuric acid). |
| `label_strength_pct` | % | The strength printed on the label, on the basis in `strength_basis`. |
| `strength_basis` | – | Trade % (grams of available chlorine per 100 mL), weight % NaOCl (household bleach), or weight % available chlorine (dry products). |
| `specific_gravity` | – | Bleach only: specific gravity at 60 °F, interpolated in OxyChem Table 2 (below). |
| `available_chlorine_g_per_l` | g/L | Liquids: grams of available chlorine (as Cl2) per litre. Trade %: label × 10. Bleach: wt % NaOCl × (Cl2 / NaOCl) × 10 × SG. |
| `available_chlorine_wt_pct` | % | Weight % available chlorine: the label value for dry products, g/L ÷ (10 × SG) for bleach; empty for trade-percent liquid chlorine (its density is not on the label). |
| `pure_compound_available_chlorine_pct` | % | Available chlorine of the pure active compound, from molar masses: NaOCl 95.25 %, Ca(OCl)2 99.18 %, dichlor dihydrate 55.40 %, trichlor 91.52 %. |
| `dose_per_10000_usgal` | US fl oz or oz | Amount that raises FC by 1 ppm in 10,000 US gallons (37,854 L): US fl oz for liquids, avoirdupois oz for solids. |
| `dose_unit_us` | – | `US fl oz` or `oz (weight)`. |
| `dose_per_m3` | mL or g | Amount that raises 1 m³ (1,000 L) by 1 ppm: 1 g of available chlorine, as mL of a liquid or g of a solid. |
| `dose_per_10_m3` | mL or g | The same for 10 m³. |
| `dose_unit_metric` | – | `mL` or `g`. |
| `cya_ppm_per_ppm_fc` | ppm per ppm | Cyanuric acid added with each 1 ppm of FC: CYA / (2 Cl2) for dichlor, CYA / (3 Cl2) for trichlor, 0 otherwise. |
| `calcium_hardness_ppm_per_ppm_fc` | ppm CaCO3 per ppm | Calcium hardness (as CaCO3) added with each 1 ppm of FC: CaCO3 / (2 Cl2) for cal-hypo, 0 otherwise. |

## Formulas and constants

- 1 ppm FC = 1 mg/L of available chlorine as Cl2, so a rise of p ppm in V litres needs p × V mg of available chlorine.
- Available chlorine is the chlorine equivalent in oxidising power to the hypochlorite present (OxyChem handbook,
  page 5). Each OCl⁻ or N–Cl group takes two electrons, as one Cl2 does: NaOCl = 1 Cl2, Ca(OCl)2 = 2, dichlor = 2,
  trichlor = 3.
- Conversions (OxyChem handbook, page 5): trade % = g/L ÷ 10; weight % available chlorine = g/L ÷ (10 × SG);
  weight % NaOCl = weight % available chlorine × (NaOCl / Cl2). The handbook rounds NaOCl / Cl2 to 1.05; this
  dataset uses the molar masses (1.0498).
- Molar masses from the CIAAW 2024 abridged standard atomic weights (H 1.0080, C 12.011, N 14.007, O 15.999,
  Na 22.990, Cl 35.45, Ca 40.078): Cl2 70.900, NaOCl 74.439, cyanuric acid 129.075, CaCO3 100.086 g/mol.
- Bleach density: OxyChem, *Sodium Hypochlorite Handbook*, Table 2 “Materials for Making 1000 Gallons of Bleach
  Solution” (page 9 of 20, standard conditions 60 °F), specific gravity against weight % NaOCl, straight-line
  interpolation between the two rows around the label value. Points used: 5.25 % → 1.075, 5.51 → 1.079,
  5.78 → 1.083, 6.04 → 1.088, 6.30 → 1.092, 7.35 → 1.109, 8.40 → 1.126. So 6 % bleach: SG 1.0872, 62.13 g/L;
  8.25 %: SG 1.1236, 88.29 g/L.
- Units: 1 US gallon = 3.785411784 L, 1 US fl oz = 29.5735295625 mL, 1 oz = 28.349523125 g.
- Rounding: g/L 2 decimals, US doses 3, doses per m³ 4, CYA and calcium factors 4.

## Sources

- CIAAW, Abridged Standard Atomic Weights 2024, https://www.ciaaw.org/abridged-atomic-weights.htm (read 26 November 2026).
- OxyChem (Occidental Chemical Corporation), *Sodium Hypochlorite Handbook*: terminology and conversions (page 5) and
  Table 2 (page 9). Copy read 26 November 2026 at
  https://www.forceflowscales.com/downloads/chemical-safety/hypochlorite/Hypo_Handbook_Oxy_Chem.pdf. Only the seven
  density points above are used; the handbook's tables are not reproduced.

## Limits

- Label strengths are the common ones; use the value printed on your product. Liquid chlorine and bleach lose
  strength in storage (faster when warm), so an old jug needs more than the table says.
- Bleach density depends on the salt and excess caustic a maker leaves in it; OxyChem's table is for bleach made
  from chlorine and caustic soda, which is how pool and household bleach is made. The earlier fit used on the site
  and in PoolPro (SG = 1.0174 + 0.01003 × %) had no source and gave 0.9 % (6 %) and 2.1 % (8.25 %) lower densities.
- Commercial dichlor sold as 56 % is the dihydrate (55.4 % in theory) with some anhydrous salt; the dose uses the label.
- Trichlor dissolves slowly (tablets in a feeder or floater); it is not a way to raise chlorine quickly.
- The free chlorine to keep for a given CYA level is not in this dataset: published charts for it are other people's
  compilations. The calculator page links to one.
- Never mix chlorine products with each other or with acid. Follow the product label, which comes first.

## Corrections

Spot an error? Open an issue with the product and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/pool/how-much-chlorine-to-add.html](https://zhukovskyi.space/calculators/pool/how-much-chlorine-to-add.html)
- App: [PoolPro](https://zhukovskyi.space/apps/poolpro/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547075), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/pool-chlorine-dose), [Hugging Face](https://huggingface.co/datasets/dredeveloper/pool-chlorine-dose)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547075.svg)](https://doi.org/10.5281/zenodo.24547075)

> Zhukovskyi, A. (2026). Pool chlorine dose to raise free chlorine by 1 ppm, with the stabilizer (CYA) and calcium each product adds: liquid chlorine, bleach, cal-hypo, dichlor and trichlor (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547075

BibTeX:

```bibtex
@misc{zhukovskyi_pool_chlorine_dose_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Pool chlorine dose to raise free chlorine by 1 ppm, with the stabilizer (CYA) and calcium each product adds: liquid chlorine, bleach, cal-hypo, dichlor and trichlor},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547075},
  url       = {https://doi.org/10.5281/zenodo.24547075}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author; the bleach densities are interpolated in the OxyChem Sodium Hypochlorite Handbook, which is not covered by this licence.
