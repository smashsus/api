# Open Library ISBN

Book edition data for an ISBN.

Source: [openlibrary.org](https://openlibrary.org/developers/api) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 openlibrary_isbn.py <ISBN>
python3 openlibrary_isbn.py <ISBN> --json
```



## Library

```python
from openlibrary_isbn import get_isbn

data = get_isbn("<ISBN>")
```

## Output shape

```json
{
  "title": "<TITLE>",
  "publish_date": "<DATE>",
  "number_of_pages": 0
}
```
