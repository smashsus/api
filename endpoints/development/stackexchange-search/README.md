# Stack Exchange search

Question search across Stack Exchange sites.

Source: [api.stackexchange.com](https://api.stackexchange.com/docs) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 stackexchange.py <QUERY> --limit 5
python3 stackexchange.py <QUERY> --limit 5 --json
```



## Library

```python
from stackexchange import search_questions

data = search_questions("<QUERY>", limit=5)
```

## Output shape

```json
{
  "items": [{"title": "...", "score": 0, "link": "...", "is_answered": true}]
}
```
