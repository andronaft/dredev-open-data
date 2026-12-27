# How long online file converters keep uploaded files (December 2026)

The longest time each of 14 online file converters says it keeps your file on its servers, in hours, with a link to
the page that says so.

It is the table from the article [How long online converters keep your files](https://zhukovskyi.space/blog/how-long-converters-keep-files/) on zhukovskyi.space.

**Snapshot, 27 December 2026.** Privacy pages change without notice. Check `checked`, and open `source` before you
rely on a row.

## Files

| File | What it is |
|---|---|
| `data/converter-file-retention.csv` | 14 rows, one per service |
| `data/converter-file-retention.json` | The same rows, plus the version and the date of the check |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence, trademark notice |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `service` | – | Name of the converter. |
| `max_hours_kept` | hours | Longest time the service says it keeps a file in ordinary use. 0 = deleted right after conversion. Empty = the page gives no number. |
| `note` | – | Conditions and exceptions, in our own words. |
| `source` | URL | The service's own page where the time was read. |
| `checked` | YYYY-MM-DD | The day the page was read. |

## Sources and method

- Each row was read on the service's own privacy, terms, help or home page on 27 December 2026.
- Days were turned into hours (3 days = 72, 7 days = 168).
- When a service has different times for different files, the ordinary case is in `max_hours_kept` and the rest is in
  `note`.

## Limits

- These are the services' statements. Nobody outside can see when a file is really deleted.
- Files saved to an account, signed documents and files shared by link often stay longer; see `note`.
- 14 services, chosen because they are well known. It is not a full list or a ranking.
- The author also makes FileForge, a free file tool that works in the browser without an upload. It is not in the table.

## Corrections

Has a service changed its page? Open an issue with the service, the new time and the link. Corrections go into the next
version with a new date.

## Related

- Article: [https://zhukovskyi.space/blog/how-long-converters-keep-files/](https://zhukovskyi.space/blog/how-long-converters-keep-files/)
- Copies of this dataset: [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/converter-file-retention)

## Version

1.0.0, 2026-12-27. First version.
