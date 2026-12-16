# Refrigerant GWP, ODP and safety class: 22 refrigerants, one source (US EPA)

One row per refrigerant: the 100-year global warming potential (GWP), the ozone depletion potential (ODP) and the
ASHRAE Standard 34 safety class of the 22 refrigerants in the
[refrigerant PT tables](https://zhukovskyi.space/calculators/hvac/refrigerant-pt-data.html) (R-410A, R-454B, R-32,
R-22, R-134a, R-404A, R-407C, R-1234yf, R-290, R-744, R-717 and others). These are the figures printed on the free PT
chart pages at [zhukovskyi.space](https://zhukovskyi.space/calculators/hvac/pt-chart/).

Why one more GWP table: published lists mix sources (IPCC AR4, AR5, AR6, maker brochures), so the same blend shows
2–3 different numbers. Here every GWP is US EPA's own figure, with the basis EPA states and the EPA page it was read
on, so the values can be compared with each other and traced.

## Files

| File | What it is |
|---|---|
| `data/refrigerant-gwp-safety.csv` | 22 rows, one per refrigerant |
| `data/refrigerant-gwp-safety.json` | The same rows, plus the titles of the source pages and the day they were read |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence and what it covers |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `refrigerant` | – | ASHRAE designation, for example R-454B. |
| `gwp_100yr` | CO₂ = 1 | 100-year GWP exactly as EPA prints it (R-290: 3.3). |
| `gwp_basis` | – | The basis EPA gives: `IPCC 2007 (AR4)`, `AR4, calculated for the blend`, `AR4`, `WMO 2022`, or `SNAP list` where the value comes from a SNAP page. |
| `gwp_source` | URL | The EPA page the GWP was read on. |
| `odp` | CFC-11 = 1 | Ozone depletion potential; `0` where EPA lists none. Non-zero only for R-22, R-12, R-408A and R-409A. |
| `odp_source` | URL | The EPA page the ODP was read on; empty when `odp` is 0. |
| `safety_class` | – | ASHRAE Standard 34 class: A1, A2L, A3 or B2L. |
| `safety_class_source` | URL | An EPA SNAP page whose "ASHRAE Designation (Safety Classification)" column prints the same class. Empty for R-717 (EPA prints B2; the newer B2L is kept) and R-12 (not on the SNAP pages read). |

## Sources

All read on 12 November 2026 (the date of each EPA page is in the JSON file):

- US EPA, [Technology Transitions GWP Reference Table](https://www.epa.gov/climate-hfcs-reduction/technology-transitions-gwp-reference-table) (updated 2 April 2026): 16 GWP values.
- US EPA, [Ozone-Depleting Substances](https://www.epa.gov/ozone-layer-protection/ozone-depleting-substances) (updated 9 April 2026): GWP and ODP of R-22 and R-12.
- US EPA SNAP, [Refrigerated Food Processing and Dispensing Equipment](https://www.epa.gov/snap/substitutes-refrigerated-food-processing-and-dispensing-equipment) (updated 20 March 2026): GWP of R-407A, R-427A, R-408A, R-409A; ODP of R-408A, R-409A.
- US EPA SNAP pages for residential AC and heat pumps, refrigerated food processing, refrigerated transport and household refrigerators (updated 16–20 March 2026): safety classes.

## Limits

- GWP depends on the IPCC report used. EPA's values here are mostly AR4 (the basis of the US AIM Act rules); the EU
  F-gas Regulation and newer IPCC reports give other numbers for the same refrigerant. Use the column `gwp_basis`
  before comparing with another list.
- Refrigerant makers' literature can differ by a unit or two (for example Arkema prints 466 for R-454B); those values
  are not mixed in.
- The safety class is the class of the refrigerant as shipped; it says nothing about a particular system's charge
  limits, which come from the equipment and from standards such as UL 60335-2-40.

## Corrections

Found a value that differs from the current EPA page? Open an issue with the refrigerant and the EPA link, or write
to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/hvac/pt-chart/](https://zhukovskyi.space/calculators/hvac/pt-chart/)
- App: [HVAC Charge](https://zhukovskyi.space/apps/hvac-charge/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24545617), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/refrigerant-gwp-safety), [Hugging Face](https://huggingface.co/datasets/dredeveloper/refrigerant-gwp-safety)

## Version

1.0.0, 2026-11-25. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24545617.svg)](https://doi.org/10.5281/zenodo.24545617)

> Zhukovskyi, A. (2026). Global warming potential, ozone depletion potential and ASHRAE safety class of 22 refrigerants, as listed by US EPA (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24545617

BibTeX:

```bibtex
@misc{zhukovskyi_refrigerant_gwp_safety_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Global warming potential, ozone depletion potential and ASHRAE safety class of 22 refrigerants, as listed by US EPA},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24545617},
  url       = {https://doi.org/10.5281/zenodo.24545617}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. GWP, ODP and class values are US federal government information (public domain in the US); the CC BY 4.0 licence covers the compilation and documentation.
