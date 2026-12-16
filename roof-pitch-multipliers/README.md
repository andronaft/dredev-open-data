# Roof pitch multipliers, 1/12 to 24/12: angle, grade, slope factor and hip/valley factor

The 24 whole-inch roof pitches from 1/12 to 24/12, each with its angle, grade, slope factor (the multiplier for rafter
length and roof area), hip and valley factor, and the same two values in inches of rafter per foot of run. It is the
table behind the [roof pitch multiplier chart](https://zhukovskyi.space/calculators/roofing/roof-pitch-multiplier-chart.html)
on zhukovskyi.space and the roof maths in the RoofCalc app.

Every number is computed from right-triangle geometry, so anyone can reproduce it; nothing is copied from a framing
manual or a code book.

## Files

| File | What it is |
|---|---|
| `data/roof-pitch-multipliers.csv` | 24 rows, one per pitch |
| `data/roof-pitch-multipliers.json` | The same rows, plus the formulas |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `pitch` | – | As written in the trade: rise per 12 in of run, `6/12`. |
| `rise_in` | in | Rise in inches per 12 in of horizontal run, 1 to 24. |
| `run_in` | in | Run, always 12. |
| `angle_deg` | ° | Angle of the roof plane from horizontal: atan(rise ÷ 12), 4 decimals. |
| `grade_pct` | % | Rise ÷ run × 100, 2 decimals. 12/12 is 100 % (45°). |
| `slope_factor` | – | √(12² + rise²) ÷ 12, 5 decimals. Horizontal run × factor = common rafter length; footprint area × factor = roof area, when every plane has this pitch. |
| `hip_valley_factor` | – | √(2 × 12² + rise²) ÷ 12, 5 decimals. Common run × factor = length of a hip or valley between two planes of this pitch meeting at 90° in plan. |
| `common_rafter_in_per_ft_run` | in/ft | √(144 + rise²): inches of common rafter per foot of run, the "length of common rafter per foot run" line of a framing square. |
| `hip_rafter_in_per_ft_run` | in/ft | √(288 + rise²): inches of hip or valley rafter per foot of common run. |

## Formulas

- A pitch of r/12 is a right triangle with legs 12 (run) and r (rise). Its hypotenuse √(144 + r²) is the sloped length
  over 12 in of run, so the slope factor is √(144 + r²) ÷ 12.
- A hip or valley runs diagonally in plan: over 12 in of common run it covers √(12² + 12²) = √288 in of plan length
  and the same rise r, so its length is √(288 + r²), and the hip/valley factor is √(288 + r²) ÷ 12.
- Angle = atan(r ÷ 12); grade = r ÷ 12 × 100 %.
- The RoofCalc app (`Pitch.factor`, `Pitch.hipFactor`) and the site's build (`calc_math.py`) use the same formulas;
  validate.py checks that they still do and that the chart on the page matches this table.

## Sources

None besides geometry: all values are computed. The page and the app that use the table are listed under Related.

## Limits

- Exact geometry for flat planes. Real rafters are measured along a line set by the birdsmouth and ridge cut, and
  overhangs, ridge board thickness and plumb cuts change the cut length: lay out the rafter, do not just multiply.
- The hip/valley factor assumes both roof planes have the same pitch and meet at a right angle in plan. Unequal
  pitches (irregular hips) need their own calculation.
- Area = footprint × slope factor holds only when every plane has the same pitch; the footprint must include the
  overhangs.
- Which pitches are allowed for a roof covering (for example the low-slope limits for asphalt shingles) is set by the
  product's instructions and the local building code, not by this table.

## Corrections

Spot an error? Open an issue with the pitch and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/roofing/roof-pitch-multiplier-chart.html](https://zhukovskyi.space/calculators/roofing/roof-pitch-multiplier-chart.html)
- App: [RoofCalc](https://zhukovskyi.space/apps/roofcalc/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547073), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/roof-pitch-multipliers), [Hugging Face](https://huggingface.co/datasets/dredeveloper/roof-pitch-multipliers)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547073.svg)](https://doi.org/10.5281/zenodo.24547073)

> Zhukovskyi, A. (2026). Roof pitch multipliers 1/12 to 24/12: angle, grade, slope (rafter) factor and hip/valley factor (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547073

BibTeX:

```bibtex
@misc{zhukovskyi_roof_pitch_multipliers_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Roof pitch multipliers 1/12 to 24/12: angle, grade, slope (rafter) factor and hip/valley factor},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547073},
  url       = {https://doi.org/10.5281/zenodo.24547073}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author from right-triangle geometry.
