# AWG and kcmil to mm²: wire sizes, nearest IEC size and DC resistance

The 20 conductor sizes used in North American wiring, 18 AWG to 500 kcmil, with their diameter, area in circular
mils and mm², the next standard metric (IEC 60228) size up, and the DC resistance at 20 °C of a copper and an
aluminium conductor of that area. It is the table behind the
[AWG to mm² converter](https://zhukovskyi.space/calculators/electrical/awg-to-mm2.html) on zhukovskyi.space and the
wire tools in the Electrician Calc app.

Every number is computed from published definitions, so anyone can reproduce it; nothing is copied from a code book.

## Files

| File | What it is |
|---|---|
| `data/awg-to-mm2.csv` | 20 rows, one per size |
| `data/awg-to-mm2.json` | The same rows, plus the constants used |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `size` | – | As written in the trade: `12 AWG`, `1/0 AWG`, `250 kcmil`. |
| `awg` | – | AWG number (`1/0` … `4/0` as written); empty for kcmil sizes. |
| `kcmil` | kcmil | Thousand circular mils; empty for AWG sizes. |
| `diameter_in` | in | Diameter of a solid round conductor of this area (5 decimals). |
| `diameter_mm` | mm | `diameter_in × 25.4`. |
| `area_cmil` | circular mil | AWG: (diameter in mils)², from the formula below. kcmil: the size × 1000. |
| `area_cmil_printed` | circular mil | The rounded value US code tables print and the calculators use (for example 6,530 for 12 AWG). Within 0.3 % of `area_cmil` (the largest gap is 18 AWG: 1,620 printed, 1,624.3 computed). |
| `area_mm2` | mm² | `area_cmil × 0.000506707479` (1 circular mil = π/4 × 0.0254² mm²). |
| `next_iec_60228_mm2` | mm² | Smallest IEC 60228 standard size (0.5, 0.75, 1, 1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300 …) that is at least `area_mm2`. A cross-section match only, not an ampacity equivalent. |
| `r20_cu_ohm_per_km` | Ω/km | DC resistance at 20 °C of solid annealed copper of this area: 0.017241 Ω·mm²/m ÷ `area_mm2` × 1000. |
| `r20_al_ohm_per_km` | Ω/km | The same for aluminium 1350: 0.028264 Ω·mm²/m. |
| `r20_cu_ohm_per_kft` | Ω/1000 ft | Copper per 1000 ft (× 0.3048). |
| `r20_al_ohm_per_kft` | Ω/1000 ft | Aluminium per 1000 ft. |

## Formulas and constants

- AWG diameter (ASTM B258): d = 0.005 in × 92^((36 − n)/39), where n is the gauge number and 1/0 = 0, 2/0 = −1,
  3/0 = −2, 4/0 = −3.
- 1 circular mil = area of a circle 0.001 in across = 0.000506707479 mm².
- Resistivity at 20 °C: copper 0.017241 Ω·mm²/m (International Annealed Copper Standard, 100 % IACS); aluminium 1350
  0.028264 Ω·mm²/m (61 % IACS).
- Rounding: diameter 5 decimals (in) or 4 (mm), areas 0.1 cmil and 0.0001 mm², resistance 5 significant figures.

## Limits

- Resistance is for a solid conductor at 20 °C. Stranded conductors are 1–3 % higher, tinned copper higher still,
  and resistance rises about 0.4 % per °C. For voltage-drop work in the US, code tables use 75 °C values; the
  calculators on zhukovskyi.space add 25 % to the 20 °C resistivity for operating temperature.
- `next_iec_60228_mm2` compares cross-sections. A metric cable's allowed current depends on its installation method
  and the local wiring rules, not on the AWG size it replaces.
- The ampacity tables of NFPA 70 (Table 310.16) and IEC 60364-5-52 are not in this dataset: they are copyrighted by
  their publishers. The converter page links to the calculators that apply them.

## Corrections

Spot an error? Open an issue with the size and your calculation, or write to mobile.support@zhukovskyi.space.

## Related

- Web calculator: [https://zhukovskyi.space/calculators/electrical/awg-to-mm2.html](https://zhukovskyi.space/calculators/electrical/awg-to-mm2.html)
- App: [Electrician Calc](https://zhukovskyi.space/apps/electrician-calc/) (Dre Dev), which uses the same data
- Copies of this dataset: [Zenodo (DOI)](https://doi.org/10.5281/zenodo.24545621), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/awg-to-mm2), [Hugging Face](https://huggingface.co/datasets/dredeveloper/awg-to-mm2)

## Version

1.0.0, 2026-11-25. Changes go into a new version with its own date; the DOI of each version stays valid.

## How to cite

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24545621.svg)](https://doi.org/10.5281/zenodo.24545621)

> Zhukovskyi, A. (2026). AWG and kcmil wire sizes in mm², circular mils, diameter, nearest IEC 60228 size and DC resistance at 20 °C (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.24545621

BibTeX:

```bibtex
@misc{zhukovskyi_awg_to_mm2_2026,
  author    = {Zhukovskyi, Andrii},
  title     = {AWG and kcmil wire sizes in mm², circular mils, diameter, nearest IEC 60228 size and DC resistance at 20 °C},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24545621},
  url       = {https://doi.org/10.5281/zenodo.24545621}
}
```

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. All values computed by the author; stranded conductors and code tables differ slightly (stranding, coating, temperature).
