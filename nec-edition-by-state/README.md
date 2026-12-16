# NEC edition in force by US state (2026)

Which edition of the National Electrical Code (NFPA 70) each US state enforces statewide, since when, and what is
being adopted next: 50 states, the District of Columbia and Puerto Rico, one row each. For 19 states the table also
says whether a homeowner may wire their own house, and on what conditions, as the state's own statute or licensing
board puts it.

It is the same list as the [NEC edition by state](https://zhukovskyi.space/calculators/electrical/nec-edition-by-state.html)
table on zhukovskyi.space and the state picker in the Electrician Calc app.

**Snapshot, 17 November 2026.** States change editions every few months. Check `checked_date`, and for anything that
matters ask the building department that issues the permit: cities and counties may amend the state's edition or
enforce a newer one.

## Counts in this version

| Statewide edition | States |
|---|---|
| NEC 2026 | 7 (CO, ME, MA, MN, ND, TX, WY) |
| NEC 2023 | 17 |
| NEC 2020 | 17 |
| NEC 2017 | 3 (IN, NV, TN) |
| NEC 2014 | 2 (MI houses, DC) |
| No statewide edition (cities and counties decide) | 5 (AZ, IL, KS, MS, MO) |
| Not confirmed | 1 (PR) |

## Files

| File | What it is |
|---|---|
| `data/nec-edition-by-state.csv` | 52 rows, one per state, DC and Puerto Rico |
| `data/nec-edition-by-state.json` | The same rows, plus the dates of the NFPA table and of the checks |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence, trademark notice |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `state_code` | – | Two-letter USPS code; DC and PR included. |
| `state` | – | Name. |
| `nec_edition` | year | NEC edition enforced statewide. Empty when `status` is not `statewide`. |
| `status` | – | `statewide`; `local_adoption` (no statewide edition that covers houses: the city or county decides); `unconfirmed` (no official source found). |
| `effective_date` | YYYY-MM-DD | The day the statewide edition took effect. |
| `note` | – | Amendments, house/commercial splits, adoptions under way, in our own words. |
| `edition_source` | URL | Where the edition and date were read: NFPA's enforcement table, or the state's own page. |
| `checked_date` | YYYY-MM-DD | The day the row was last read against its source. |
| `homeowner_may_wire` | – | `yes`, `no`, `local` (decided by the city or county), or empty = not checked yet. |
| `homeowner_condition` | – | The state's conditions for owner work, paraphrased in one sentence. A permit and inspection are still required almost everywhere. |
| `homeowner_source` | URL | The statute or licensing-board page the owner rule was read on. |

## Sources and method

- Editions and effective dates: [NFPA, NEC enforcement maps](https://www.nfpa.org/education-and-research/electrical/nec-enforcement-maps),
  whose table NFPA dates 3 August 2026, read row by row against the app's list on 16 November and again on
  17 November 2026. Where a state's own page was newer (an adoption after 3 August), the row says so in `note` and
  `edition_source` names that page. The District of Columbia comes from its own code page.
- Owner work: the state's statute or electrical licensing board, read on 16 November 2026 for the 20 most populous
  states, Idaho added on 17 November; Illinois, Massachusetts and the other states are not checked yet (empty).
- Only facts (edition, date, yes/no) and our own one-sentence summaries are here. No text or table layout is copied
  from NFPA 70 or NFPA's website.

## Limits

- "Statewide" is where the code starts, not where it ends: cities and counties may amend or replace it, and the
  inspector's edition is the one the work is checked against.
- Some states split houses and commercial work (Michigan, Indiana, North Carolina); see `note`.
- The owner-work column is a summary, not legal advice. Read the linked statute before doing work yourself.

## Corrections

A state changed its edition? Open an issue with the state, the edition, the effective date and an official link, or
write to mobile.support@zhukovskyi.space. Corrections go into the next version with a new date.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/electrical/nec-edition-by-state.html](https://zhukovskyi.space/calculators/electrical/nec-edition-by-state.html)
- App: [Electrician Calc](https://zhukovskyi.space/apps/electrician-calc/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24545613), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/nec-edition-by-state), [Hugging Face](https://huggingface.co/datasets/dredeveloper/nec-edition-by-state)

## Version

1.0.0, 2026-11-25. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24545613.svg)](https://doi.org/10.5281/zenodo.24545613)

> Zhukovskyi, A. (2026). National Electrical Code (NEC) edition in force in each US state, DC and Puerto Rico, with homeowner-wiring rules (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24545613

BibTeX:

```bibtex
@misc{zhukovskyi_nec_edition_by_state_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {National Electrical Code (NEC) edition in force in each US state, DC and Puerto Rico, with homeowner-wiring rules},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24545613},
  url       = {https://doi.org/10.5281/zenodo.24545613}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. Facts only, in our own words: no text or table layout is copied from NFPA 70 or NFPA's pages. NEC®, National Electrical Code® and NFPA 70® are registered trademarks of the National Fire Protection Association; this dataset is not affiliated with or endorsed by NFPA.
