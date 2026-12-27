# IMDb suggestion search

Autocomplete/search suggestions from IMDb's internal suggestion host. Unofficial endpoint — not a documented public API.

- Source: https://v3.sg.media-imdb.com/suggestion/x/{query}.json
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 imdb.py avatar --limit 5
python3 imdb.py avatar --limit 5 --json
```



## Library

```python
from imdb import search_titles

data = search_titles("avatar", limit=5)
```

## Output shape

```json
{
  "results": [{"id": "tt0000000", "title": "...", "type": "movie", "year": 2009, "stars": "...", "image": "https://..."}]
}
```
