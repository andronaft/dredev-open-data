# Vapour pressure deficit (VPD) table: 15–35 °C × 30–90 % relative humidity

Vapour pressure deficit for every whole degree from 15 to 35 °C and every 5 % relative humidity from 30 to 90 %
(273 rows), for the air and for a leaf 2 °C cooler than the air, with the saturation and actual vapour pressure and
the dew point. It is the table behind the [VPD chart](https://zhukovskyi.space/calculators/hydroponics/vpd-chart.html)
on zhukovskyi.space and the VPD screen of the GrowLab hydroponics app.

Every number is computed from one published formula, FAO-56 Eq. 11, so anyone can reproduce it.

## Files

| File | What it is |
|---|---|
| `data/vpd-table.csv` | 273 rows, one per air temperature and humidity |
| `data/vpd-table.json` | The same rows, plus the formula and the leaf offset used |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `air_temp_c` | °C | Air temperature, 15 to 35 in steps of 1. |
| `rh_pct` | % | Relative humidity of the air, 30 to 90 in steps of 5. |
| `es_air_kpa` | kPa | Saturation vapour pressure at the air temperature (Eq. 11 below). |
| `ea_kpa` | kPa | Actual vapour pressure of the air: `es_air_kpa × rh_pct / 100`. |
| `vpd_air_kpa` | kPa | Air VPD, the leaf taken at air temperature: `es_air_kpa − ea_kpa`. |
| `leaf_temp_c` | °C | Leaf temperature for the leaf VPD: air temperature − 2 °C. |
| `es_leaf_kpa` | kPa | Saturation vapour pressure at the leaf temperature. |
| `vpd_leaf_kpa` | kPa | Leaf VPD: `es_leaf_kpa − ea_kpa`. Negative where the leaf is at or below the dew point: water condenses on it. |
| `dew_point_c` | °C | Dew point: the temperature at which `e° = ea_kpa`. |

## Formulas

- Saturation vapour pressure, FAO Irrigation and Drainage Paper 56 (Allen, Pereira, Raes & Smith, 1998), Chapter 3,
  Eq. 11: e°(T) = 0.6108 × exp(17.27 × T / (T + 237.3)) kPa, T in °C.
- Leaf VPD = e°(T_leaf) − e°(T_air) × RH / 100: the air spaces inside a leaf are saturated at leaf temperature, and the
  air holds RH % of what it could hold at air temperature. Same formula as GrowLab (`leafVpd` in
  `lib/feature/calc.dart`).
- Leaf offset: −2 °C, GrowLab's default ("Leaves are usually a little cooler than the air"). Your own offset, measured
  with an infrared thermometer, can differ; for another offset recompute the last two VPD columns with the formula.
- Dew point: Eq. 11 solved for T, T = 237.3 x / (17.27 − x) with x = ln(e_a / 0.6108) (FAO-56 Eq. 14 defines the dew
  point by e°(T_dew) = e_a).
- Rounding: pressures to 0.001 kPa, temperatures to 0.1 °C, each from the unrounded values.

## Checks

- `es_air_kpa` equals the e° that FAO prints in Annex 2, Table 2.3 at all 21 temperatures from 15 to 35 °C, to the
  printed three decimals (for example 2.338 kPa at 20 °C, 3.168 at 25 °C, 4.243 at 30 °C; table read on 26 November
  2026 at https://www.fao.org/4/x0490e/x0490e0j.htm).
- 25 °C at 50 % gives 1.584 kPa air VPD, and air 25 °C / leaf 23 °C at 60 % gives 0.908 kPa leaf VPD, the values in
  GrowLab's unit tests.
- `check.py` recomputes every value from the formula.

## Sources

- FAO, *Crop evapotranspiration: Guidelines for computing crop water requirements*, FAO Irrigation and Drainage
  Paper 56, Chapter 3, Eq. 11: https://www.fao.org/4/x0490e/x0490e07.htm
- The same paper, Annex 2, Table 2.3 (used only as a check): https://www.fao.org/4/x0490e/x0490e0j.htm

## Limits

- No target bands are in the data. The VPD ranges growers aim for (GrowLab ships 0.4–0.8 kPa for seedlings and
  cuttings, 0.8–1.2 vegetative and 1.0–1.5 flower and fruit as editable defaults) are guidance from extension and
  trade sources, not measurements, and they depend on the crop.
- Eq. 11 is the saturation pressure over water. Below 0 °C (some dew points at low humidity) the pressure over ice is
  slightly lower; the dew points below 0 °C here are the frost-free value from the same formula.
- Leaf temperature varies across a canopy and with light; the leaf columns are for an assumed −2 °C offset only.
- Air pressure does not enter VPD; the values hold at any altitude.

## Corrections

Spot an error? Open an issue with the row and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/hydroponics/vpd-chart.html](https://zhukovskyi.space/calculators/hydroponics/vpd-chart.html)
- App: [GrowLab](https://zhukovskyi.space/apps/growlab/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547085), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/vpd-table), [Hugging Face](https://huggingface.co/datasets/dredeveloper/vpd-table)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547085.svg)](https://doi.org/10.5281/zenodo.24547085)

> Zhukovskyi, A. (2026). Vapour pressure deficit (VPD) table by air temperature and relative humidity, with leaf VPD and dew point, from FAO-56 Eq. 11 (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547085

BibTeX:

```bibtex
@misc{zhukovskyi_vpd_table_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Vapour pressure deficit (VPD) table by air temperature and relative humidity, with leaf VPD and dew point, from FAO-56 Eq. 11},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547085},
  url       = {https://doi.org/10.5281/zenodo.24547085}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author from FAO-56 Eq. 11; the FAO values quoted in the README are used only to check the formula.
