# What stays hidden in files after common tools (December 2026)

111 results of 10 hands-on tests: a file with invented private data (GPS coordinates, author, comments, hidden rows and slides, a deleted page, a cropped margin) went through 24 services, programs and system components, and the result was read to see what is still in it. One small file and one run each, default settings, 27 December 2026.

**Snapshot, 27 December 2026.** Services change without notice. Test your own file before you rely on a row.

## Files

| File | What it is |
|---|---|
| `data/hidden-data-after-conversion.csv` | 111 rows, one per tool and hidden item |
| `data/hidden-data-after-conversion.json` | The same rows, plus the version and the date |
| `CITATION.cff` | How to cite |
| `LICENSE.md` | Licence, trademark notice |

## Columns

| Column | Unit | Meaning |
|---|---|---|
| `test` | – | Id of the test: one test file and one question. |
| `tool` | – | Service, program or system component, with its version when it has one. |
| `operation` | – | What was done with the file. |
| `hidden_item` | – | What was in the test file and is easy to overlook. |
| `left` | – | yes = it is in the result (visible or readable from the file), no = it is not. |
| `note` | – | Conditions and details. |
| `page` | URL | The page that describes the test file and the method. |
| `tested` | YYYY-MM-DD | The day of the test. |

## The tests

| Test | Rows | Method and test file |
|---|---|---|
| `pdf-delete-page` | 10 | [page](https://zhukovskyi.space/tools/fileforge/guides/deleted-page-still-in-pdf/) |
| `pdf-crop` | 5 | [page](https://zhukovskyi.space/tools/fileforge/guides/cropped-pdf-hidden-part/) |
| `document-cropped-picture` | 2 | [page](https://zhukovskyi.space/tools/fileforge/guides/cropped-picture-in-word/) |
| `pdf-redact` | 10 | [page](https://zhukovskyi.space/tools/fileforge/guides/redact-pdf-properly/) |
| `photo-convert` | 24 | [page](https://zhukovskyi.space/tools/fileforge/guides/photo-location-after-converting/) |
| `photo-to-pdf` | 6 | [page](https://zhukovskyi.space/tools/fileforge/guides/photo-location-in-pdf/) |
| `video-convert` | 12 | [page](https://zhukovskyi.space/tools/fileforge/guides/video-location/) |
| `word-to-pdf` | 15 | [page](https://zhukovskyi.space/tools/fileforge/guides/word-to-pdf-comments-and-author/) |
| `excel-export` | 15 | [page](https://zhukovskyi.space/tools/fileforge/guides/hidden-rows-and-sheets-in-excel/) |
| `slides-to-pdf` | 12 | [page](https://zhukovskyi.space/tools/fileforge/guides/hidden-slides-and-notes-in-pdf/) |

In 42 of 111 rows the hidden item was still there. That number says nothing about a "score": the tests ask different
questions, and not every tool was in every test.

## Limits

- One small file with invented data and one run per tool, with default settings. Some services have an option that
  changes the result and that was not touched.
- A Google file was opened in Google Docs, Sheets or Slides and exported through Google Drive.
- The test videos were written on a computer in the format of the two phones, not filmed with them.
- The author makes FileForge, one of the tools in the table. Its rows are for the version after 1.10; version 1.10 and
  older had faults in some of these tests, described on the pages.

## Corrections

Do you get another result? Open an issue with the tool, the date and, if you can, a test file without private data.

## Related

- Pages: [https://zhukovskyi.space/blog/what-converters-leave-in-your-files/](https://zhukovskyi.space/blog/what-converters-leave-in-your-files/)
- Copies of this dataset: [GitHub](https://github.com/andronaft/dredev-open-data/tree/main/hidden-data-after-conversion)

## Version

1.0.0, 2026-12-27. First version.
