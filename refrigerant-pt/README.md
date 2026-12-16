# Refrigerant pressure-temperature tables for 22 refrigerants

Saturation pressure against temperature, one row every 5 °F, as CSV and JSON: 22 refrigerants, 883 rows.
These are the tables behind the PT charts and the superheat and subcooling calculator at
[zhukovskyi.space/calculators](https://zhukovskyi.space/calculators/hvac/pt-chart/).

- Dataset page: https://zhukovskyi.space/calculators/hvac/refrigerant-pt-data.html
- Version 1.0.0, published 2026-11-20
- Licence: CC BY 4.0 for the compilation (see `LICENSE.md`)
- Companion dataset: GWP, ODP and safety class of the same 22 refrigerants (`refrigerant-gwp-safety`)

Nothing here was measured by me. 17 refrigerants are read from three published manufacturer tables, where the only
arithmetic is unit conversion. 5 (R-290, R-600a, R-744, R-717, R-12) are computed with the open-source CoolProp
library. Each row names its source.

## Files

| File | What it is |
|---|---|
| `data/refrigerant-pt.csv` | The rows, one per refrigerant and temperature |
| `data/refrigerant-pt.json` | The same rows, plus column descriptions, sources and one line per refrigerant |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence and what it covers |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `refrigerant` | – | ASHRAE designation, for example R-454B. |
| `safety_class` | – | ASHRAE Standard 34 safety class as used on the chart pages (A1, A2L, A3, B2L). |
| `temp_f` | °F | Saturation temperature. One row every 5 °F, as the source charts are printed. |
| `temp_c` | °C | The same temperature in Celsius, rounded to 0.01. |
| `liquid_psig` | psi, gauge | Liquid (bubble point) pressure. For a refrigerant with one column this is the saturation pressure. Negative means below atmospheric pressure. |
| `vapor_psig` | psi, gauge | Vapor (dew point) pressure. Empty where the source prints one column, and for the few vapor cells left out (see below). |
| `liquid_psia` | psi, absolute | liquid_psig + 14.695949. |
| `vapor_psia` | psi, absolute | vapor_psig + 14.695949. |
| `liquid_kpa` | kPa, absolute | liquid_psia × 6.894757. |
| `vapor_kpa` | kPa, absolute | vapor_psia × 6.894757. |
| `source` | – | Id of the source of the row; the sources are listed below and in the JSON file. |

## Sources

| Id | Source | What the source says it is based on | Refrigerants | Retrieved |
|---|---|---|---|---|
| `arkema-2025` | [Arkema Forane® Pressure Temperature Chart (PPC/SDC 05-2025)](https://forane.arkema.com/files/live/sites/shared_arkema/files/downloads/fluorochemicals/Forane%20Ref%20PT%20Regular%20Chart%20EN) | NIST REFPROP 10.0 (stated on the chart) | R-410A, R-454B, R-32, R-22, R-134a, R-404A, R-407C, R-448A, R-449A, R-452A, R-513A | 2026-10-25 |
| `arkema-2019` | [Arkema Forane® Pressure-Temperature Wall Chart, Americas (2019)](https://forane.arkema.com/files/live/sites/fluorogases_forane_arkema/files/downloads/literature/general-forane-literature/forane-wall-chart-americas.pdf) | NIST REFPROP 9.0 (stated on the chart) | R-407A, R-507A, R-427A, R-408A, R-409A | 2026-10-25 |
| `chemours-yf` | [Chemours, Thermodynamic Properties of Opteon™ YF, Engineering (I/P) Units](https://www.opteon.com/en/-/media/files/opteon/opteon-yf-thermodynamic-properties-eng.pdf) | Manufacturer saturation table, 1 °F steps, psia | R-1234yf | 2026-10-26 |
| `coolprop` | [CoolProp 8.0.0, saturation pressure computed for this data set](http://www.coolprop.org/) | Open-source property library (MIT licence); Helmholtz-energy equations of state from the literature | R-290, R-600a, R-744, R-717, R-12 | 2026-11-20 |

## How the values got here

- The Arkema charts print gauge pressure (psig) every 5 °F, and inches of mercury below one atmosphere for vacuum
  cells. A script read both PDFs cell by cell; the values were copied, not recalculated. In these files the vacuum
  cells are converted to negative psi (1 inHg = 0.4911541 psi), so one column has one unit.
- The Chemours table gives absolute pressure (psia). The 5 °F rows were kept and turned into gauge pressure by
  subtracting the standard atmosphere, 14.695949 psi, then rounded the way the printed charts are: to 0.1 psi above
  atmospheric pressure and to 0.1 inHg below it. The source itself gives more digits.
- R-290, R-600a, R-744, R-717 and R-12 are computed: saturation pressure of the pure fluid at each temperature with
  CoolProp 8.0.0 (`PropsSI("P", "T", T, "Q", 0, fluid)`), kept to 0.01 psi. The PT charts on zhukovskyi.space for
  these five were read from the NIST Chemistry WebBook; the computed values agree with them within 0.04 psi. The
  files carry the computed values, so every number here is either a manufacturer's printed cell or the output of
  MIT-licensed software.
- `liquid_psia`, `vapor_psia`, `liquid_kpa`, `vapor_kpa` and `temp_c` are plain unit conversions of the columns next
  to them.
- R-427A is taken from the 2019 Arkema chart, because the 2025 edition prints two cells of another refrigerant in
  its 150 °F row.
- A few vapor cells of R-448A, R-449A and R-452A, and the rows of R-513A below −20 °F, are left out: the 2025 chart
  prints those vacuum cells in a unit that does not match its legend, so they were not re-interpreted.

## Checks

Arkema's R-454B columns agree with Chemours' 1 °F table for Opteon XL41 within 0.06 psi, and values interpolated
between rows agree with CoolProp 8.0 (NIST reference equations). Details:
[methodology](https://zhukovskyi.space/calculators/methodology.html). No outside trade professional or laboratory
has reviewed the files.

## Limits

Reference data. Charging targets and procedures come from the equipment manufacturer's data plate and installation
instructions. The tables stop where the printed charts stop; there is no extrapolation. Gauge pressure assumes sea
level.

## Citing one refrigerant

If your work depends on one refrigerant, cite the manufacturer's table or CoolProp from the Sources list as well
(see "How to cite" below for this dataset).

## Corrections

Found a wrong cell? Open an issue with the refrigerant, the temperature and the source you compared with, or write
to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/hvac/pt-chart/](https://zhukovskyi.space/calculators/hvac/pt-chart/)
- Dataset page: [https://zhukovskyi.space/calculators/hvac/refrigerant-pt-data.html](https://zhukovskyi.space/calculators/hvac/refrigerant-pt-data.html)
- App: [HVAC Charge](https://zhukovskyi.space/apps/hvac-charge/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24545607), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/refrigerant-pt), [Hugging Face](https://huggingface.co/datasets/dredeveloper/refrigerant-pt)

## Version

1.0.0, 2026-11-20. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24545607.svg)](https://doi.org/10.5281/zenodo.24545607)

> Zhukovskyi, A. (2026). Refrigerant pressure-temperature (saturation) tables for 22 refrigerants (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24545607

BibTeX:

```bibtex
@misc{zhukovskyi_refrigerant_pt_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Refrigerant pressure-temperature (saturation) tables for 22 refrigerants},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24545607},
  url       = {https://doi.org/10.5281/zenodo.24545607}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. The values in the arkema-* and chemours-yf rows were published by Arkema and Chemours; the CC BY 4.0 licence covers the compilation, the conversions and the documentation, not those numbers.
