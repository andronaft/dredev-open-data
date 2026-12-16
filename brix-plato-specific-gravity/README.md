# Degrees Brix and Plato to specific gravity, gravity points and potential alcohol

Degrees Brix or Plato (sugar % by weight) to specific gravity for 0 to 40 degrees in steps of 0.5 (81 rows), with
gravity points, the ASBC polynomial back to degrees, and the alcohol the wort or must would reach if it fermented to
1.000. It is the table behind the [Brix, Plato and SG chart](https://zhukovskyi.space/calculators/brewing/brix-plato-sg-chart.html)
on zhukovskyi.space and the gravity tools of the Ferment app (cider, mead, wine, beer).

Every number is computed from published formulas, so anyone can reproduce it.

## Files

| File | What it is |
|---|---|
| `data/brix-plato-specific-gravity.csv` | 81 rows, one per half degree |
| `data/brix-plato-specific-gravity.json` | The same rows, plus the formulas and where each is published |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `degrees` | °Bx / °P | Degrees Brix or Plato, 0 to 40 in steps of 0.5. |
| `sg` | SG | Specific gravity from the Lyons equation (below), 5 decimals. |
| `gravity_points` | points | `(sg − 1) × 1000`: 1.050 is 50 points. |
| `degrees_back_asbc` | °P | The ASBC polynomial applied to `sg`. The gap to `degrees` shows how far the two published formulas disagree (at most 0.05 °). |
| `potential_abv_pct` | % ABV | Alcohol if it ferments to 1.000: `(sg − 1.000) × 131.25`. |
| `potential_abv_hall_pct` | % ABV | The same by Michael Hall's formula with FG = 1.000. |

## Formulas

| What | Formula | Published |
|---|---|---|
| Degrees to SG | SG = 1 + °P / (258.6 − (°P / 258.2 × 227.1)) | Brewer's Friend, Brix converter, as the Lyons equation: https://www.brewersfriend.com/brix-converter/ |
| SG to degrees | °P = −616.868 + 1111.14 SG − 630.272 SG² + 135.997 SG³ | ASBC polynomial, as published by Brewer's Friend: https://www.brewersfriend.com/plato-to-sg-conversion-chart/ |
| ABV, standard | (OG − FG) × 131.25 | Brewer's Friend, ABV calculator: https://www.brewersfriend.com/2011/06/16/alcohol-by-volume-calculator-updated/ |
| ABV, Hall | 76.08 (OG − FG) / (1.775 − OG) × FG / 0.794 | Michael L. Hall, "Brew by the Numbers: Add Up What's in Your Beer", *Zymurgy*, Summer 1995; same Brewer's Friend page |

These are the formulas of the Ferment app (`lib/calc/gravity.dart`), which cites the same pages. Like most homebrew
tools it treats Brix and Plato as one scale: both are sucrose % by weight and differ only in the third decimal of SG
at brewing gravities. Rounding: SG to 5 decimals, the rest to 0.01, each from the unrounded value.

## Checks

- Against the US National Bureau of Standards sucrose table, Circular C457 (Snyder & Hammond, 1946), Table 1,
  apparent specific gravity 20°/20 °C (read 26 November 2026 at
  https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular457.pdf). Five printed values are used as a check:

  | °Brix | NBS C457 apparent SG 20/20 | `sg` here | ASBC polynomial on the NBS SG |
  |---|---|---|---|
  | 0 | 1.00000 | 1.00000 | −0.003 |
  | 10 | 1.04003 | 1.04003 | 10.001 |
  | 20 | 1.08297 | 1.08298 | 19.999 |
  | 30 | 1.12913 | 1.12919 | 29.975 |
  | 40 | 1.17874 | 1.17904 | 39.892 |

  The Lyons equation matches to the fifth decimal up to 10 °Bx and stays within 0.0003 (0.3 gravity points) up to
  40 °Bx; the ASBC polynomial gives the Brix back within 0.03 ° up to 30 °Bx and 0.11 ° at 40 °Bx.
- The Ferment app's unit tests: 12 ° → 1.0484, 24 ° → 1.1014, SG 1.050 → 12.39 °P, SG 1.100 → 23.8 °P.
- `check.py` recomputes every value.

## Sources

- Brewer's Friend, Brix converter: https://www.brewersfriend.com/brix-converter/
- Brewer's Friend, Plato to SG conversion chart: https://www.brewersfriend.com/plato-to-sg-conversion-chart/
- Brewer's Friend, Alcohol by volume calculator: https://www.brewersfriend.com/2011/06/16/alcohol-by-volume-calculator-updated/
- Michael L. Hall, "Brew by the Numbers: Add Up What's in Your Beer", *Zymurgy*, Summer 1995.
- National Bureau of Standards, Circular C457 (1946), used only as a check:
  https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular457.pdf

The Brewer's Friend pages are the ones the Ferment app cites (checked by the app on 26 October 2026); they refused
automated access on 26 November 2026, so the formulas here were taken from the app's code and checked against the
NBS table and the app's tests instead.

## Limits

- The SG is the apparent specific gravity of a sugar solution at 20 °C, what a hydrometer calibrated at 20 °C reads in
  a pure sugar solution. Wort, juice and must contain other solids; read gravity at the instrument's calibration
  temperature or correct it.
- A refractometer reads Brix, not SG: before fermentation divide the reading by the wort correction factor (often
  about 1.04) before using this table, and once alcohol is present a refractometer reading needs a separate
  correction (Sean Terrill's formula, used in the Ferment app), not this table.
- Potential alcohol assumes all the sugar ferments to a gravity of 1.000. Yeast stops earlier at high gravities: above
  about 30 °Bx (15–18 % ABV) the potential is a ceiling, not a forecast. Both ABV formulas are empirical homebrew
  estimates; Hall's reads higher for strong drinks.

## Corrections

Spot an error? Open an issue with the row and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/brewing/brix-plato-sg-chart.html](https://zhukovskyi.space/calculators/brewing/brix-plato-sg-chart.html)
- App: [Ferment](https://zhukovskyi.space/apps/ferment/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547087), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/brix-plato-specific-gravity), [Hugging Face](https://huggingface.co/datasets/dredeveloper/brix-plato-specific-gravity)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547087.svg)](https://doi.org/10.5281/zenodo.24547087)

> Zhukovskyi, A. (2026). Degrees Brix and Plato to specific gravity, gravity points and potential alcohol, 0 to 40 degrees in steps of 0.5 (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547087

BibTeX:

```bibtex
@misc{zhukovskyi_brix_plato_specific_gravity_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Degrees Brix and Plato to specific gravity, gravity points and potential alcohol, 0 to 40 degrees in steps of 0.5},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547087},
  url       = {https://doi.org/10.5281/zenodo.24547087}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author from the published formulas; the five NBS Circular C457 values quoted in the README (a US government work) are used only as a check.
