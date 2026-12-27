# Games “without ads” in store search

I searched the stores for games without ads and wrote down what came back: 903 results of 33 searches on 27 December
2026. Most of the games found have ads.

| Store | Searches | Results | Different apps | Marked as having ads |
|---|---|---|---|---|
| Google Play, US | 12 | 355 | 315 | 241 (77 %) |
| Google Play, Germany | 9 | 255 | 235 | 180 (77 %) |
| App Store, US | 12 | 293 | 247 | 159 (64 %) |

It is the data behind three articles:
[Android games without ads for older parents](https://zhukovskyi.space/blog/phone-games-without-ads-for-older-parents/),
[the iPhone list](https://zhukovskyi.space/blog/iphone-games-without-ads-for-older-parents/) and
[Handyspiele ohne Werbung](https://zhukovskyi.space/blog/handyspiele-ohne-werbung/) (German).

## Files

| File | What it is |
|---|---|
| `data/no-ads-game-search.csv` | 903 rows, one per search result |
| `data/no-ads-game-search.json` | The same rows, empty cells as null |
| `check.py` | Checks, run by `validate.py` in the parent folder |
| `CITATION.cff`, `LICENSE.md` | How to cite, licence |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `store` | – | Google Play or App Store. |
| `country` | – | Store country: US or DE. |
| `search` | – | The search phrase as typed. |
| `position` | – | Place in the results of that search, from 1. |
| `app_id` | – | Package name (Google Play) or numeric id (App Store). |
| `name` | – | App name on that day, extra spaces removed. |
| `has_ads` | – | yes if Google Play shows “Contains ads” / “Enthält Werbung”, or if the App Store age rating lists advertising; otherwise no. |
| `collects_ad_data` | – | App Store only: yes if the privacy label lists data used for third-party advertising. Empty for Google Play. |
| `in_app_purchases` | – | yes if the store page says the app has in-app purchases. |
| `price` | currency | Price of the download; 0.00 is free. Empty for one App Store app whose price was not returned. |
| `currency` | – | USD or EUR. |
| `ratings` | – | App Store only: number of ratings in the US. Empty for Google Play. |
| `checked` | – | Date, YYYY-MM-DD. |

## How it was collected

- Google Play: the web search of play.google.com for apps, up to 30 results a phrase, then the store page of every app found.
- App Store: Apple's public search interface, up to 25 results a phrase, then the App Store page of every app.
- The searches are in the `search` column. An app that came up in several searches has a row for each, so count `app_id` within a
  store and country, not rows.

## Limits

- One day, no account. A phone with a history can get another order and other apps.
- The developer declares the ads mark, and the store does not promise that it is right. “no” means the page has no mark.
- Google's mark does not cover offers to buy something inside the game.
- Three more German searches came back empty and are not in the data.
- The phrases are puzzle and card games that older people often play. They are not a sample of all games.

## Corrections

Open an issue with the app and a link to its store page, or write to mobile.support@zhukovskyi.space.

## Copies

[Zenodo (DOI)](https://doi.org/10.5281/zenodo.25680525), [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/no-ads-game-search), [Hugging Face](https://huggingface.co/datasets/dredeveloper/no-ads-game-search)

## Version

1.0.0, 2026-12-27.

## How to cite

> Zhukovskyi, A. (2026). Do searches for games without ads return games without ads? 903 results from Google Play (US, Germany) and the App Store (US) (Version 1.0.0) [Data set]. Dre Dev. https://doi.org/10.5281/zenodo.25680525

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), see `LICENSE.md`. App names belong to their owners and are used only to identify the apps. Dre Dev, the author, publishes games without ads and is not neutral.
