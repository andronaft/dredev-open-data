# Dre Dev open data

Small, checked reference tables for trades and hobbies (HVAC, electrical, pools, roofing, concrete, aquariums,
hydroponics, brewing, shift work), as CSV and JSON, with a source for every value. They are the tables behind the free
calculators at [zhukovskyi.space/calculators](https://zhukovskyi.space/calculators/) and the
[Dre Dev apps](https://zhukovskyi.space/apps/). Every dataset is CC BY 4.0 and has its own DOI on Zenodo.

| Dataset | Rows | What it is | On the site | DOI |
|---|---|---|---|---|
| [`refrigerant-pt`](refrigerant-pt/) | 883 | Refrigerant PT tables: 22 refrigerants | [page](https://zhukovskyi.space/calculators/hvac/refrigerant-pt-data.html) | [10.5281/zenodo.24545607](https://doi.org/10.5281/zenodo.24545607) |
| [`refrigerant-gwp-safety`](refrigerant-gwp-safety/) | 22 | Refrigerant GWP, ODP and safety class (US EPA) | [page](https://zhukovskyi.space/calculators/hvac/pt-chart/) | [10.5281/zenodo.24545617](https://doi.org/10.5281/zenodo.24545617) |
| [`nec-edition-by-state`](nec-edition-by-state/) | 52 | NEC edition in force by US state (2026) | [page](https://zhukovskyi.space/calculators/electrical/nec-edition-by-state.html) | [10.5281/zenodo.24545613](https://doi.org/10.5281/zenodo.24545613) |
| [`awg-to-mm2`](awg-to-mm2/) | 20 | AWG and kcmil to mm²: sizes and resistance | [page](https://zhukovskyi.space/calculators/electrical/awg-to-mm2.html) | [10.5281/zenodo.24545621](https://doi.org/10.5281/zenodo.24545621) |
| [`aquarium-ammonia-fraction`](aquarium-ammonia-fraction/) | 961 | Un-ionized ammonia (NH3) % by pH and temperature | [page](https://zhukovskyi.space/calculators/aquarium/ammonia-toxicity-chart.html) | [10.5281/zenodo.24547079](https://doi.org/10.5281/zenodo.24547079) |
| [`brix-plato-specific-gravity`](brix-plato-specific-gravity/) | 81 | Brix / Plato to specific gravity, 0–40 ° | [page](https://zhukovskyi.space/calculators/brewing/brix-plato-sg-chart.html) | [10.5281/zenodo.24547087](https://doi.org/10.5281/zenodo.24547087) |
| [`pool-chlorine-dose`](pool-chlorine-dose/) | 8 | Pool chlorine dose per 1 ppm, 8 products | [page](https://zhukovskyi.space/calculators/pool/how-much-chlorine-to-add.html) | [10.5281/zenodo.24547075](https://doi.org/10.5281/zenodo.24547075) |
| [`public-holidays-rest-rules`](public-holidays-rest-rules/) | 14 | Rest between shifts and public holidays | [page](https://zhukovskyi.space/calculators/shifts/public-holidays-and-rest.html) | [10.5281/zenodo.24547077](https://doi.org/10.5281/zenodo.24547077) |
| [`rebar-sizes-us-eu-canada`](rebar-sizes-us-eu-canada/) | 30 | Rebar sizes: US, EU and Canada (area, mass) | [page](https://zhukovskyi.space/calculators/concrete/rebar-size-chart.html) | [10.5281/zenodo.24547083](https://doi.org/10.5281/zenodo.24547083) |
| [`roof-pitch-multipliers`](roof-pitch-multipliers/) | 24 | Roof pitch multipliers: 1/12 to 24/12 | [page](https://zhukovskyi.space/calculators/roofing/roof-pitch-multiplier-chart.html) | [10.5281/zenodo.24547073](https://doi.org/10.5281/zenodo.24547073) |
| [`seawater-salinity-specific-gravity`](seawater-salinity-specific-gravity/) | 91 | Seawater salinity to specific gravity (EOS-80) | [page](https://zhukovskyi.space/calculators/aquarium/salinity-to-specific-gravity.html) | [10.5281/zenodo.24547081](https://doi.org/10.5281/zenodo.24547081) |
| [`shift-rota-patterns`](shift-rota-patterns/) | 13 | Shift rota patterns: hours and days off | [page](https://zhukovskyi.space/calculators/shifts/) | [10.5281/zenodo.24547071](https://doi.org/10.5281/zenodo.24547071) |
| [`vpd-table`](vpd-table/) | 273 | VPD table: 15–35 °C × 30–90 % RH (FAO-56) | [page](https://zhukovskyi.space/calculators/hydroponics/vpd-chart.html) | [10.5281/zenodo.24547085](https://doi.org/10.5281/zenodo.24547085) |
| [`no-ads-game-search`](no-ads-game-search/) | 903 | Games “without ads” in store search | [page](https://zhukovskyi.space/blog/phone-games-without-ads-for-older-parents/) | [10.5281/zenodo.25680525](https://doi.org/10.5281/zenodo.25680525) |
| [`no-ads-search-seven-countries`](no-ads-search-seven-countries/) | 3,203 | “No ads” in Google Play search, seven countries | [page](https://zhukovskyi.space/blog/does-searching-no-ads-work-on-google-play/) | [10.5281/zenodo.25680529](https://doi.org/10.5281/zenodo.25680529) |
| [`durak-odds`](durak-odds/) | 20 | Durak odds by seat and trumps | [page](https://zhukovskyi.space/blog/how-to-play-durak/) | [10.5281/zenodo.25680531](https://doi.org/10.5281/zenodo.25680531) |

Each folder has a README (columns, units, sources, limits, how to cite), `CITATION.cff`, `LICENSE.md` and the data in
`data/`. Each dataset is also on Zenodo with its own DOI; the links are in its README.

## Rules these tables follow

- Every value either comes from a named public source (with the link and the day it was read) or is computed from a
  published definition with the formula written down.
- In the reference tables nothing is measured by us and nothing is estimated. Where a source was unclear, the cell is left
  empty and the README says why.
- The three sets about games (`no-ads-game-search`, `no-ads-search-seven-countries`, `durak-odds`) are our own counts and
  simulations. Their READMEs say how each was made and what it can’t tell you.
- No copyrighted code tables: NFPA 70 and IEC 60364 ampacity tables are not here.

## Check the files

```bash
python3 validate.py --data-only
```

checks every file against its README and metadata (columns, row counts, units, ranges, unit conversions).

## Corrections

Open an issue with the row, the value you expect and your source. Corrections go into a new version; old versions
keep their DOI.
