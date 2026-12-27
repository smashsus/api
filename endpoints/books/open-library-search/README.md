# Open Library search

Search book works.

Source: [openlibrary.org](https://openlibrary.org/developers/api) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 openlibrary.py <QUERY> --limit 5
python3 openlibrary.py <QUERY> --limit 5 --json
```



## Library

```python
from openlibrary import search_books

data = search_books("<QUERY>", limit=5)
```

## Output shape

```json
{
  "numFound": 0,
  "docs": [{"title": "<TITLE>", "author_name": ["<AUTHOR>"], "first_publish_year": 0}]
}
```
