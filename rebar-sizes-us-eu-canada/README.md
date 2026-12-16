# Rebar sizes of the US, Europe and Canada: nominal diameter, area and mass

Thirty reinforcing bar sizes in one table: US inch-pound bars #3 to #18 (ASTM A615/A615M), European bars Ø6 to
Ø40 mm (EN 10080) and Canadian metric bars 10M to 55M (CSA G30.18). Each row has the nominal diameter in mm and
inches, and the cross-sectional area and mass per metre and per foot computed from that diameter. It is the table
behind the [rebar size chart](https://zhukovskyi.space/calculators/concrete/rebar-size-chart.html) on
zhukovskyi.space and the rebar tools of the SlabCalc app.

Only the nominal diameters come from the standards. Area and mass are computed here with one formula and one steel
density, so the three systems can be compared and anyone can reproduce every value. The standards' own tables are
not reproduced.

## Files

| File | What it is |
|---|---|
| `data/rebar-sizes-us-eu-canada.csv` | 30 rows, one per bar size |
| `data/rebar-sizes-us-eu-canada.json` | The same rows, plus the source URLs and constants |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `system` | – | `US` (inch-pound bar numbers), `EU` (European metric) or `CA` (Canadian metric). |
| `designation` | – | Bar size as written: `#4`, `Ø12`, `15M`. |
| `standard` | – | The standard that defines the size: `ASTM A615/A615M`, `EN 10080` or `CSA G30.18`. |
| `nominal_diameter_mm` | mm | Nominal diameter. US bars are defined in inches; this is the inch value × 25.4 (3 decimals). |
| `nominal_diameter_in` | in | Nominal diameter in inches (4 decimals; exact for US bars). |
| `area_mm2` | mm² | π/4 × d², 2 decimals. |
| `area_in2` | in² | `area_mm2` ÷ 645.16, 4 decimals. |
| `mass_kg_per_m` | kg/m | Area × 7,850 kg/m³, 4 decimals. |
| `weight_lb_per_ft` | lb/ft | `mass_kg_per_m` × 0.3048 ÷ 0.45359237, 4 decimals. |
| `diameter_checked_in` | – | The free published table in which the nominal diameter was checked (see Sources); empty for Ø14 and Ø28. |

## Formulas and constants

- Area = π/4 × d² from the nominal diameter d.
- Mass = area × 7,850 kg/m³, the steel density behind the printed nominal masses: CS2:2012 states 0.00785 kg per
  mm² per metre, and the RSIC table gives 7.850 kg/m for the 1,000 mm² of 35M. The US weights correspond to
  490 lb/ft³ (7,849 kg/m³); the difference is 0.01 %.
- 1 in = 25.4 mm, 1 ft = 0.3048 m, 1 lb = 0.45359237 kg.
- The nominal diameter of a deformed bar is the diameter of a plain round bar of the same mass per length; the bar
  measured over its ribs is larger.

## Sources

Nominal diameters, read on 26 November 2026, with the key used in `diameter_checked_in`:

- `caltrans-bdd-13.1`: California Department of Transportation, Bridge Design Details 13.1 "Reinforcement"
  (September 2025), Table 13.1.1 "ASTM Standard Reinforcing Bar Data", #3 to #18.
  https://dot.ca.gov/-/media/dot-media/programs/engineering/documents/bridgedesigndetails/chapter-12/202509bdd131reinforcement-a11y.pdf
- `hk-cs2-2012`: Civil Engineering and Development Department, Hong Kong, Construction Standard CS2:2012 "Steel
  Reinforcing Bars for the Reinforcement of Concrete", clause 1.4.1 and Table 2 (6 to 50 mm, preferred 8 to 40 mm),
  the same metric series as EN 10080. https://www.cedd.gov.hk/filemanager/eng/content_77/cs2_2012.pdf
- `rsic-mosp-2020`: Reinforcing Steel Institute of Canada, *Reinforcing Steel – Manual of Standard Practice*, fifth
  Canadian edition (2020), Appendix Table 1A "Reinforcing Steel Bars, Nominal Dimensions" (CSA G30.18 bars 10M to
  55M). The manual is sold by RSIC: https://rebar.org/
- Ø14 and Ø28 are in the EN 10080 preferred series but not in CS2:2012; we found no free official table printing
  them. A European bar's nominal diameter is its name, so only their place in the series is unchecked.

The standards themselves (ASTM A615/A615M, EN 10080:2005, CSA G30.18:21) are not free; they are named only to
identify the sizes.

## Limits

- Nominal areas and masses printed in the standards are rounded (for example 200 mm² and 1.570 kg/m for 15M) and
  differ from the computed values by up to 0.6 % (15M: 1.578 kg/m computed from 16.0 mm). Use the printed values
  where a specification or a schedule calls for them.
- Actual bars are allowed a mass tolerance (several percent, by standard and size) and are larger over the ribs than
  their nominal diameter: use the deformed or outside diameter for clearances and bending pins.
- Grades, yield strength, bend diameters, lap and development lengths are not in this dataset; they come from the
  standards, the design code and the engineer.
- Ø6 to Ø40 is the common European range; EN 10080 also covers other diameters (for example 50 mm).

## Corrections

Spot an error? Open an issue with the bar size and your source, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/concrete/concrete-slab-calculator.html](https://zhukovskyi.space/calculators/concrete/concrete-slab-calculator.html)
- Dataset page: [https://zhukovskyi.space/calculators/concrete/rebar-size-chart.html](https://zhukovskyi.space/calculators/concrete/rebar-size-chart.html)
- App: [SlabCalc](https://zhukovskyi.space/apps/slabcalc/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547083), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/rebar-sizes-us-eu-canada), [Hugging Face](https://huggingface.co/datasets/dredeveloper/rebar-sizes-us-eu-canada)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547083.svg)](https://doi.org/10.5281/zenodo.24547083)

> Zhukovskyi, A. (2026). Reinforcing bar sizes of the US (#3–#18), Europe (Ø6–Ø40) and Canada (10M–55M): nominal diameter, area and mass computed at 7,850 kg/m³ (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547083

BibTeX:

```bibtex
@misc{zhukovskyi_rebar_sizes_us_eu_canada_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Reinforcing bar sizes of the US (#3–#18), Europe (Ø6–Ø40) and Canada (10M–55M): nominal diameter, area and mass computed at 7,850 kg/m³},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547083},
  url       = {https://doi.org/10.5281/zenodo.24547083}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. Area and mass computed by the author; only the nominal diameters come from ASTM A615/A615M, EN 10080 and CSA G30.18, whose own tables are not reproduced. ASTM, EN and CSA standard names are used only to identify the sizes.
