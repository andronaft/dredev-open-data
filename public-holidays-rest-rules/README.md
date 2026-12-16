# Minimum daily rest between shifts, and public holidays, by country

How much rest the law gives a worker between two working days, in the UK, Ireland, Germany, Spain, France, Italy, the
Netherlands, Poland, Brazil, Mexico, the United States and Ukraine, with the statute and a link to the official text;
and the public holidays of the same places, one row per day. These are the rules and holidays the ShiftWise shift
calendar app uses for its rest warning and holiday pay, and the table on the
[public holidays and rest between shifts](https://zhukovskyi.space/calculators/shifts/public-holidays-and-rest.html)
page on zhukovskyi.space.

## Files

| File | What it is |
|---|---|
| `data/public-holidays-rest-rules.csv` | The main table: 14 rows, one per country or UK region |
| `data/public-holidays.csv` | 631 rows, one per public holiday: UK 2019–2028, the other countries 2026–2028 |
| `data/public-holidays-rest-rules.json` | Both: `rows` (the main table) and `holidays`, plus the sources |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `region` | – | `england-and-wales`, `scotland`, `northern-ireland` (gov.uk's keys), or the country: `ireland`, `germany`, `spain`, `france`, `italy`, `netherlands`, `poland`, `brazil`, `mexico`, `united-states`, `ukraine`. |
| `country_code` | – | ISO 3166-1 alpha-2 (`GB` for the three UK regions). |
| `region_name` | – | Name of the country or UK region. |
| `min_daily_rest_hours` | h | Minimum consecutive rest between working days for an adult worker, as the statute states it. Empty for Mexico and the United States (no general rule) and Ukraine (the rule is relative: twice the previous shift). |
| `rest_rule` | – | The rule in plain English, with the exceptions written into the same article. |
| `rest_law` | – | Statute and article. |
| `rest_law_url` | – | The official text, read on 26 November 2026. |
| `holidays_scope` | – | Which holidays are listed and their legal basis. |
| `holidays_source_url` | – | Official source of the holiday rules. Empty for Germany: the nine days are those common to all 16 state holiday laws. |
| `holiday_years` | – | The years `public-holidays.csv` covers for this region. |
| `holidays_in_2027` | days | Number of public holidays in 2027. |
| `holidays_2027` | – | The 2027 holidays as `date name`, separated by `; `. |

## Columns of public-holidays.csv

| Column | Meaning |
|---|---|
| `region` | As above. |
| `country_code` | As above. |
| `date` | ISO date of the day off (for the UK and the US the day it is observed, which may be a substitute day). |
| `weekday` | Monday … Sunday. |
| `name` | Name in English. UK names are gov.uk's. |
| `note` | `substitute day` (gov.uk), `observed (falls on …)` for US federal holidays moved off a weekend, or Ukraine's martial-law note; otherwise empty. |

## Daily rest, as read on 26 November 2026

| Where | Rule | Statute |
|---|---|---|
| Great Britain | 11 consecutive hours in each 24 hours | Working Time Regulations 1998, reg. 10(1) |
| Northern Ireland | 11 consecutive hours in each 24 hours | Working Time Regulations (Northern Ireland) 2016, reg. 12(1) |
| Ireland | 11 consecutive hours in each 24 hours | Organisation of Working Time Act 1997, s. 11 (revised text, Law Reform Commission) |
| Germany | 11 uninterrupted hours; 1 hour less in some sectors | Arbeitszeitgesetz § 5 |
| Spain | 12 hours between the end of one working day and the start of the next | Estatuto de los Trabajadores, art. 34.3 |
| France | 11 consecutive hours | Code du travail, L3131-1 |
| Italy | 11 consecutive hours every 24 hours | D.lgs. 66/2003, art. 7 |
| Netherlands | 11 uninterrupted hours in 24, once a week down to 8 | Arbeidstijdenwet, art. 5:3(2) |
| Poland | 11 uninterrupted hours in every 24 | Kodeks pracy, art. 132 § 1 |
| Brazil | 11 consecutive hours between two working days | CLT, art. 66 |
| Ukraine | at least twice the previous shift, lunch included | КЗпП, ст. 59 |
| Mexico | none between working days; at most 12 hours of work a day | Ley Federal del Trabajo, arts. 58–69 |
| United States | no federal rule | Fair Labor Standards Act (Department of Labor) |

The EU countries' rules carry out Directive 2003/88/EC, article 3 (11 consecutive hours in every 24). Young workers
get more (12 hours in the UK and the Netherlands, for example). Collective agreements, compensatory rest and sector
rules (health care, transport, emergency services) can change the number for a particular job.

## Where the holidays come from

- **UK** (England and Wales, Scotland, Northern Ireland), 2019–2028: [gov.uk/bank-holidays.json](https://www.gov.uk/bank-holidays.json),
  fetched 26 November 2026, with one-off holidays (VE Day 2020, the 2022 Platinum Jubilee and state funeral, the 2023
  coronation, Scotland's 2026 World Cup holiday) and substitute days. Contains public sector information licensed
  under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
  The dates are the same as the copy in the ShiftWise app; `make.py` stops if they differ.
- **The other countries**, 2026–2028: computed from each country's national rules as listed in `holidays_scope`
  (fixed dates, Easter by the anonymous Gregorian algorithm, the Orthodox Easter for Ukraine, and the Monday and
  observed-day rules). The 2026 dates equal the ones the ShiftWise app pins in its tests, which were checked against
  the official lists in October and November 2026.

## Limits

- National holidays only. German states, Spanish autonomous communities, Brazilian states and cities, Italian patron
  saints, US states and Alsace-Moselle add their own; Spain's regions can also swap national days.
- A public holiday is not always a paid day off: that depends on the contract or collective agreement (the
  Netherlands, the US private sector). In Ireland a holiday on a weekend stays on its date and gives an entitlement
  instead. In Ukraine, while martial law lasts, these days are not days off: Law 2136-IX, art. 6 part 6, suspends
  art. 73 of the Labour Code ([text](https://zakon.rada.gov.ua/laws/show/2136-20), read 26 November 2026).
- Years before 2026 (outside the UK) and after 2028 are not included: several countries changed their lists recently
  (Ireland 2023, Ukraine 2023, Brazil 2024, Poland 2025, Italy 2026).
- Not legal advice. Check the current text of the law, your contract and any collective agreement.

## Corrections

Spot an error? Open an issue with the row and the official source, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/shifts/public-holidays-and-rest.html](https://zhukovskyi.space/calculators/shifts/public-holidays-and-rest.html)
- App: [ShiftWise: Shift Work Calendar](https://zhukovskyi.space/apps/shiftwise/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24547077), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/public-holidays-rest-rules), [Hugging Face](https://huggingface.co/datasets/dredeveloper/public-holidays-rest-rules)

## Version

1.0.0, 2026-11-26. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24547077.svg)](https://doi.org/10.5281/zenodo.24547077)

> Zhukovskyi, A. (2026). Minimum daily rest between shifts by country, with the statute, and public holidays of the UK, Ireland, Germany, Spain, France, Italy, the Netherlands, Poland, Brazil, Mexico, the United States and Ukraine (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24547077

BibTeX:

```bibtex
@misc{zhukovskyi_public_holidays_rest_rules_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {Minimum daily rest between shifts by country, with the statute, and public holidays of the UK, Ireland, Germany, Spain, France, Italy, the Netherlands, Poland, Brazil, Mexico, the United States and Ukraine},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24547077},
  url       = {https://doi.org/10.5281/zenodo.24547077}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. UK bank holiday dates and names are from gov.uk under the Open Government Licence v3.0; laws are cited, not reproduced; everything else is the author's compilation and computation.
