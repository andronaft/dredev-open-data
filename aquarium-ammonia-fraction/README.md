# Un-ionized ammonia (NH3) as a percentage of total ammonia, by pH and temperature

How much of the ammonia in fresh water is in the toxic un-ionized form (NH3), for every 0.1 pH unit from 6.0 to 9.0
and every whole degree from 0 to 30 °C (961 rows). Aquarium, pond and aquaculture test kits measure total ammonia
(NH3 + NH4⁺); multiply the reading by `nh3_pct / 100` to get the free NH3. It is the table behind the
[ammonia toxicity chart](https://zhukovskyi.space/calculators/aquarium/ammonia-toxicity-chart.html) on
zhukovskyi.space and the free-ammonia calculator of the TankLog aquarium app.

Every number is computed from one published equation, so anyone can reproduce it; no table is copied.

## Files

| File | What it is |
|---|---|
| `data/aquarium-ammonia-fraction.csv` | 961 rows, one per temperature and pH |
| `data/aquarium-ammonia-fraction.json` | The same rows, plus the equation and its sources |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `temp_c` | °C | Water temperature, 0 to 30 in steps of 1. |
| `temp_f` | °F | The same temperature in Fahrenheit, `temp_c × 9/5 + 32`, to 0.1. |
| `ph` | – | pH, 6.0 to 9.0 in steps of 0.1. |
| `pka` | – | pKa of the ammonium ion at this temperature (equation below), 4 decimals. |
| `nh3_pct` | % | Un-ionized ammonia as a percentage of total ammonia, 4 significant figures. |

## Equation

K. Emerson, R. C. Russo, R. E. Lund and R. V. Thurston (1975), *Aqueous ammonia equilibrium calculations: effect of pH
and temperature*, Journal of the Fisheries Research Board of Canada 32, 2379–2383,
https://doi.org/10.1139/f75-274. US EPA prints it in this form in the *1999 Update of Ambient Water Quality Criteria for
Ammonia* (EPA-822-R-99-014, p. 2, Eqs. 3–4) and in *Aquatic Life Ambient Water Quality Criteria for Ammonia –
Freshwater 2013* (EPA-822-R-13-001, p. 7):

- pKa = 0.09018 + 2729.92 / (273.2 + t), t in °C;
- NH3 % = 100 / (1 + 10^(pKa − pH)); the rest, 100 − NH3 %, is ammonium (NH4⁺).

Rounding: each column from the unrounded values.

## Checks

- 38 cells of the Emerson et al. percent-NH3 table, as US EPA reproduces it in *Ambient Water Quality Criteria for
  Ammonia – 1984* (EPA 440/5-85-001, p. 3), are reproduced within one unit of the last printed digit, for example
  0.396 % at 20 °C and pH 7.0, 5.38 % at 25 °C and pH 8.0, 44.6 % at 30 °C and pH 9.0. The largest gap is 0.41 % of
  the value: the table prints three significant figures.
- The values of the TankLog app's unit tests: 25 °C, pH 7.0 → 0.56 %; 25 °C, pH 8.0 → 5.4 %; 20 °C, pH 7.0 → 0.40 %.
- The app writes the temperature as t + 273.15 K; the 273.2 that EPA prints changes NH3 % by at most 0.42 % of
  itself, below the rounding of the published table, which matches 273.2 best.
- `check.py` recomputes every row.

## Limits

- Fresh water of low ionic strength. In sea water and very hard water the NH3 share is lower at the same pH and
  temperature (EPA's 1984 document points to separate salt-water tables); do not use this table for reef or marine
  tanks.
- pH is the main lever: a 0.1 pH error moves NH3 % by about 25 %. Use a calibrated meter or a fresh test kit, and
  measure pH and temperature at the same time as ammonia.
- No toxicity thresholds are included. Safe levels depend on the species, the exposure time and the water, and
  EPA's criteria for wild waters are not limits for aquarium fish.
- The test-kit reading must be total ammonia. Kits that read "ammonia-nitrogen" (NH3-N) give the NH3 share as
  nitrogen; multiply by 17.03 / 14.007 = 1.216 to convert to NH3.

## Corrections

Spot an error? Open an issue with the temperature, pH and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/aquarium/ammonia-toxicity-chart.html](https://zhukovskyi.space/calculators/aquarium/ammonia-toxicity-chart.html)
- App: [TankLog](https://zhukovskyi.space/apps/tanklog/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547079), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/aquarium-ammonia-fraction), [Hugging Face](https://huggingface.co/datasets/dredeveloper/aquarium-ammonia-fraction)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547079.svg)](https://doi.org/10.5281/zenodo.24547079)

> Zhukovskyi, A. (2026). Un-ionized ammonia (NH3) as a percentage of total ammonia by pH (6.0–9.0) and temperature (0–30 °C), Emerson et al. (1975) equation as used by US EPA (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547079

BibTeX:

```bibtex
@misc{zhukovskyi_aquarium_ammonia_fraction_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Un-ionized ammonia (NH3) as a percentage of total ammonia by pH (6.0–9.0) and temperature (0–30 °C), Emerson et al. (1975) equation as used by US EPA},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547079},
  url       = {https://doi.org/10.5281/zenodo.24547079}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author from the Emerson et al. (1975) equation; the published table values quoted in check.py are used only to check it.
