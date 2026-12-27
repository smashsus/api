# TVmaze show search

TV show search results.

Source: [tvmaze.com](https://www.tvmaze.com/api) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 tvmaze.py <QUERY>
python3 tvmaze.py <QUERY> --json
```



## Library

```python
from tvmaze import search_shows

data = search_shows("<QUERY>")
```

## Output shape

```json
[
  {"score": 0.0, "show": {"id": 0, "name": "<SHOW>", "premiered": "<DATE>"}}
]
```
