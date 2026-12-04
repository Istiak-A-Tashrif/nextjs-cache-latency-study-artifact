# Literature survey (RQ4)

Structured survey of how 52 candidate studies (32 included) on web rendering strategies and web caching report their measurements, coded against pitfalls P1-P6.

- `PROTOCOL.md` - search, screening, coding scheme, verification and retrieval log.
- `search/` - OpenAlex search script (`search.py`), raw records and the records kept after each screening stage; retrieval helpers (`fetch.sh`, `fetch.mjs`).
- `coding/` - `codes.py` (every screening decision and code, with a supporting quotation), `analyze.py` (writes `coding.csv` and `summary.json`), `verify.py` and its output `verify-pass2.txt` (second verification pass), `snippets.py` (sentence extraction).
- `bib/included.bib` - references of the included studies.
- `fulltext/totext.swift` - PDF text extraction (macOS PDFKit).

Full texts are not redistributed; obtain them from the DOIs in `coding/coding.csv` and save them as `fulltext/<id>.pdf` to rerun `snippets.py` or `verify.py`.
Reproduce the counts: `python3 coding/analyze.py` (run from this directory).
