# iTunes song search

Song search from the iTunes Search API.

Source: [itunes.apple.com](https://performance-partners.apple.com/search-api) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 itunes.py <TERM> --limit 5
python3 itunes.py <TERM> --limit 5 --json
```



## Library

```python
from itunes import search_songs

data = search_songs("<TERM>", limit=5)
```

## Output shape

```json
{
  "resultCount": 0,
  "results": [{"trackName": "...", "artistName": "...", "trackViewUrl": "..."}]
}
```
