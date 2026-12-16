# Shift rota patterns, day by day, with hours and days off

Thirteen common shift rotas written out one day at a time, with what each adds up to: shifts and days off per cycle,
the average week, the days off in an average year, and the longest stretch of work and of rest. It is the table behind
the [shift pattern calendars](https://zhukovskyi.space/calculators/shifts/) on zhukovskyi.space and the presets of the
ShiftWise shift calendar app.

Every number is counted from the cycle, so anyone can reproduce it.

## Files

| File | What it is |
|---|---|
| `data/shift-rota-patterns.csv` | 13 rows, one per pattern |
| `data/shift-rota-patterns.json` | The same rows, plus where each part was read and the formulas |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `pattern` | – | Short key, the same as in the ShiftWise app and the site's code (`4on4off`, `pitman`, `dupont` …). |
| `name` | – | Name of the pattern. |
| `cycle` | – | One letter per day of the cycle, starting on day 1: `D` day and `N` night (12 h), `E` early, `L` late and `X` night (8 h), `T` 10-hour day, `W` 9 to 5, `F` 24 hours, `O` off. |
| `cycle_runs` | – | The cycle as runs: `D×2 O×2 D×3 O×2 D×2 O×3` for 2-2-3. |
| `cycle_days` | days | Length of the cycle. |
| `shifts_per_cycle` | shifts | Working days in one cycle. |
| `days_off_per_cycle` | days | Days off in one cycle. |
| `shift_types` | – | The letters used, with the shift length; for the ShiftWise presets also the app's default times (for example `D = day, 12 h (07:00–19:00)`). Users change the times in the app. |
| `shift_hours` | h | Scheduled length of each shift. Within one pattern every shift has the same length. |
| `hours_per_cycle` | h | `shifts_per_cycle × shift_hours`. |
| `avg_hours_per_week` | h/week | `hours_per_cycle ÷ cycle_days × 7`. |
| `days_off_per_year` | days/year | `days_off_per_cycle ÷ cycle_days × 365.25`: the average year. A single calendar year has a whole number, which depends on the day the cycle starts. |
| `longest_run_of_shifts` | shifts | Most shifts in a row, counted across the end of one cycle into the next. |
| `longest_break_days` | days | Most days off in a row, counted the same way. |
| `in_shiftwise_app` | – | `yes` if the pattern is a preset in the ShiftWise app. |
| `site_page` | – | The pattern's calendar page on zhukovskyi.space; empty if it has none. |
| `sequence_source` | – | Where the day-by-day sequence was read (URLs), `defined by its name` (3 on 3 off), or the ShiftWise preset. |

## Where the sequences come from

- The six site patterns (4 on 4 off, 2-2-3 Pitman, DuPont, 3 on 3 off, 4 on 3 off, Continental): read from the pages
  named in `sequence_source` on 12 November 2026 (Wikipedia "Shift plan", Soon's shift pattern guides, RosterElf's
  shift patterns guide). They are general descriptions of well-known patterns, written out here one day at a time.
- The ShiftWise presets: `lib/feature/patterns.dart` in the app, where a test pins each cycle. Four patterns are in
  both places (4 on 4 off, Pitman, DuPont, 3 on 3 off); `make.py` stops if the two sequences differ.
- 8-hour codes: the site's Continental page writes mornings and afternoons as `M` and `A`; here they are `E` and `L`,
  the letters of the app.

## Limits

- Scheduled hours only. Unpaid breaks (the app's defaults are 60 minutes on a 12-hour shift and 30 on an 8-hour one),
  leave, overtime and public holidays are not taken off or added.
- One length per pattern. Real rotas mix lengths (a short Friday, a 10-hour night) and every employer runs variants:
  go by your own rota.
- Why the four-crew rotas all average 42 hours: a year has 8,766 hours on average, and four crews covering all of
  them work 8,766 ÷ 4 = 2,191.5 hours each, or 42 a week. 3 on 3 off also averages 42; the week-based rotas average 40.
- Nothing here says whether a rota is lawful where you work. Rest between shifts and weekly hours are set by national
  law and collective agreements; see the companion dataset of daily rest rules.

## Corrections

Spot an error? Open an issue with the pattern and your count, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/shifts/](https://zhukovskyi.space/calculators/shifts/)
- App: [ShiftWise: Shift Work Calendar](https://zhukovskyi.space/apps/shiftwise/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547071), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/shift-rota-patterns), [Hugging Face](https://huggingface.co/datasets/dredeveloper/shift-rota-patterns)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547071.svg)](https://doi.org/10.5281/zenodo.24547071)

> Zhukovskyi, A. (2026). Shift rota patterns written out day by day: 4 on 4 off, 2-2-3 Pitman, DuPont, Continental and others, with average hours per week and days off per year (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547071

BibTeX:

```bibtex
@misc{zhukovskyi_shift_rota_patterns_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Shift rota patterns written out day by day: 4 on 4 off, 2-2-3 Pitman, DuPont, Continental and others, with average hours per week and days off per year},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547071},
  url       = {https://doi.org/10.5281/zenodo.24547071}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author from the day-by-day cycles; pattern names are common usage, and employers run their own variants.
