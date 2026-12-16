# Seawater salinity to density and specific gravity (EOS-80)

Density and specific gravity of seawater for every 0.5 ppt of salinity from 0 to 45 (91 rows), on the three
reference scales that refractometers and hydrometers use, plus the dissolved salts per litre. It is the table behind
the [salinity and specific gravity converter](https://zhukovskyi.space/calculators/aquarium/salinity-to-specific-gravity.html)
on zhukovskyi.space and the salinity tools of the TankLog aquarium app.

Every number is computed from the international equation of state of seawater, so anyone can reproduce it.

## Files

| File | What it is |
|---|---|
| `data/seawater-salinity-specific-gravity.csv` | 91 rows, one per salinity |
| `data/seawater-salinity-specific-gravity.json` | The same rows, plus the definitions and sources |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `salinity_ppt` | ppt (g/kg) | Practical salinity, 0 to 45 in steps of 0.5. On the practical salinity scale it has no unit; for natural seawater it equals parts per thousand by mass to within about 0.5 %. |
| `density_25c_kg_m3` | kg/m³ | Density at 25 °C and one atmosphere, to 0.001. |
| `sg_25_25` | – | Specific gravity 25/25 °C (77/77 °F): density at 25 °C ÷ density of pure water at 25 °C. The scale of hobby refractometers and most aquarium hydrometers. |
| `sg_20_20` | – | Specific gravity 20/20 °C (68/68 °F). |
| `sg_60_60f` | – | Specific gravity 60/60 °F (15.556/15.556 °C), the classic hydrometer scale. |
| `salt_g_per_l` | g/L | Dissolved salts in one litre of this water at 25 °C: `salinity_ppt × density_25c_kg_m3 / 1000`. |

## Equation

The one-atmosphere international equation of state of seawater (EOS-80): F. J. Millero and A. Poisson (1981),
*International one-atmosphere equation of state of seawater*, Deep-Sea Research 28A, 625–629,
https://doi.org/10.1016/0198-0149(81)90122-9, adopted by UNESCO (1981, Unesco Technical Papers in Marine Science 36) and
given as an algorithm in N. P. Fofonoff and R. C. Millard (1983), *Algorithms for computation of fundamental properties
of seawater*, Unesco Technical Papers in Marine Science 44 (https://repository.oceanbestpractices.org/handle/11329/109).

- Pure water (SMOW): ρw(t) = 999.842594 + 6.793952×10⁻² t − 9.095290×10⁻³ t² + 1.001685×10⁻⁴ t³ − 1.120083×10⁻⁶ t⁴
  + 6.536332×10⁻⁹ t⁵ kg/m³.
- Seawater: ρ(S, t) = ρw(t) + A S + B S^1.5 + C S², with A = 0.824493 − 4.0899×10⁻³ t + 7.6438×10⁻⁵ t² − 8.2467×10⁻⁷ t³
  + 5.3875×10⁻⁹ t⁴, B = −5.72466×10⁻³ + 1.0227×10⁻⁴ t − 1.6546×10⁻⁶ t², C = 4.8314×10⁻⁴.
- Specific gravity t/t = ρ(S, t) / ρw(t). Rounding: SG to 5 decimals, density to 0.001 kg/m³, salts to 0.01 g/L.

## Checks

- The equation reproduces the UNESCO one-atmosphere check values to 0.00001 kg/m³: ρ(0, 5 °C) = 999.96675,
  ρ(0, 25 °C) = 997.04796, ρ(35, 5 °C) = 1027.67547, ρ(35, 25 °C) = 1023.34306 kg/m³ (the values the TankLog app's
  unit tests pin).
- TankLog's tests: 35 ppt reads SG 1.02637 at 25/25 °C; SG 1.025 is 33.2 ppt; 100 L of 35 ppt water holds 3,581.7 g of
  dissolved salts.
- `check.py` recomputes every row with the equation written out a second time.

## Limits

- One atmosphere (the surface), natural seawater composition. Artificial salt mixes are close to it but not identical.
- The temperatures of EOS-80 are on the 1968 temperature scale (IPTS-68); at 0–40 °C it differs from ITS-90 by less
  than 0.01 °C, far below what changes these values.
- A specific-gravity reading is only on one of these scales if the instrument is calibrated for it and, for a
  hydrometer, read at its calibration temperature. Glass and plastic expand with temperature, so this table is not
  a temperature correction for a hydrometer read at tank temperature: use the maker's correction chart.
- `salt_g_per_l` counts dissolved salts only. Commercial salt mixes also hold water and differ by brand: follow the
  package and confirm with a calibrated refractometer.
- No target ranges are included.

## Corrections

Spot an error? Open an issue with the salinity and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/aquarium/salinity-to-specific-gravity.html](https://zhukovskyi.space/calculators/aquarium/salinity-to-specific-gravity.html)
- App: [TankLog](https://zhukovskyi.space/apps/tanklog/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547081), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/seawater-salinity-specific-gravity), [Hugging Face](https://huggingface.co/datasets/dredeveloper/seawater-salinity-specific-gravity)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547081.svg)](https://doi.org/10.5281/zenodo.24547081)

> Zhukovskyi, A. (2026). Seawater salinity (0–45 ppt) to density and specific gravity at 25/25 °C, 20/20 °C and 60/60 °F, from the UNESCO one-atmosphere equation of state EOS-80 (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547081

BibTeX:

```bibtex
@misc{zhukovskyi_seawater_salinity_specific_gravity_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Seawater salinity (0–45 ppt) to density and specific gravity at 25/25 °C, 20/20 °C and 60/60 °F, from the UNESCO one-atmosphere equation of state EOS-80},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547081},
  url       = {https://doi.org/10.5281/zenodo.24547081}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author from the published EOS-80 equation; the UNESCO check values quoted in check.py are used only to check it.
