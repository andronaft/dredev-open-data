# “No ads” in Google Play search, seven countries

People who want a game without ads type “no ads” into the search. I ran the same searches with and without those words on
27 December 2026 and noted which of the games found are marked “Contains ads”. The words hardly change the list.

| Country | Words added | Marked as having ads, plain search | With the words |
|---|---|---|---|
| United States | no ads | 175 of 231 (76 %) | 172 of 241 (71 %) |
| Germany | ohne werbung | 123 of 173 (71 %) | 125 of 173 (72 %) |
| France | sans pub | 180 of 238 (76 %) | 187 of 234 (80 %) |
| Spain | sin anuncios | 174 of 242 (72 %) | 184 of 230 (80 %) |
| Italy | senza pubblicità | 181 of 240 (75 %) | 183 of 233 (79 %) |
| Poland | bez reklam | 164 of 210 (78 %) | 187 of 227 (82 %) |
| Ukraine | без реклами | 192 of 242 (79 %) | 189 of 228 (83 %) |

The first result is the exception: 52 of 54 are marked in the plain search, 37 of 54 with the words.

It is the data behind [Does adding “no ads” to a Google Play search help?](https://zhukovskyi.space/blog/does-searching-no-ads-work-on-google-play/)
([Ukrainian version](https://zhukovskyi.space/blog/chy-dopomahaie-poshuk-bez-reklamy/)). A smaller, earlier set with the App Store
and prices is in [`no-ads-game-search`](https://github.com/andronaft/dredev-open-data/tree/main/no-ads-game-search).

## Files

| File | What it is |
|---|---|
| `data/no-ads-search-seven-countries.csv` | 3,203 rows, one per search result |
| `data/no-ads-search-seven-countries.json` | The same rows, empty cells as null |
| `check.py` | Checks, run by `validate.py` in the parent folder |
| `CITATION.cff`, `LICENSE.md` | How to cite, licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `country` | – | Store country: US, DE, FR, ES, IT, PL or UA. |
| `language` | – | Language of the search and of the store page: en, de, fr, es, it, pl or uk. |
| `genre` | – | Kind of game, in English; the same eight in every country. |
| `search` | – | The search phrase as typed. |
| `no_ads_words` | – | yes if the phrase has the local words for “no ads”, no for the plain search. |
| `position` | – | Place in the results of that search, from 1. |
| `app_id` | – | Google Play package name. |
| `name` | – | App name on the US store page, extra spaces removed. Empty for one app whose page could not be read. |
| `has_ads` | – | yes if the store page shows “Contains ads”, otherwise no. Empty for the same app. |
| `in_app_purchases` | – | yes if the store page shows “In-app purchases”, otherwise no. Empty for the same app. |
| `checked` | – | Date, YYYY-MM-DD. |

## How it was collected

- Eight kinds of game: solitaire, sudoku, mahjong, chess, word search, nonogram, water sort, match 3. Each was searched on
  play.google.com in the local language, with and without the local words for “no ads”, up to 30 results or so a search.
- The store page of every app found was opened once, and the two labels were read from its header.
- An app has a row for every search it came up in, so count `app_id`, not rows, when you count apps.

## Limits

- One day, a desktop browser, no account. A phone with a history can get another order and other apps.
- The developer declares the ads mark, and the store does not promise that it is right. “no” means the page has no mark.
- “water sort ohne werbung” and “wortsuche ohne werbung” returned nothing in Germany. The tables above leave out both of
  those pairs; their plain searches are in the data.
- One app (`com.aquila12.motmelesdirect`) had no readable page.
- The translations of the genre names are mine. In some countries people may use other words.

## Corrections

Open an issue with the app and a link to its store page, or write to mobile.support@zhukovskyi.space.

## Copies

[Zenodo (DOI)](https://doi.org/10.5281/zenodo.25680529), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/no-ads-search-seven-countries), [Hugging Face](https://huggingface.co/datasets/dredeveloper/no-ads-search-seven-countries)

## Version

1.0.0, 2026-12-27.

## How to cite

> Zhukovskyi, A. (2026). Does adding “no ads” to a Google Play search help? 3,203 results in seven countries (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.25680529

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. App names belong to their owners and are used only to identify the apps. Dre Dev, the author, publishes games without ads and is not neutral.
