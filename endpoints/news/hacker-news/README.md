# Hacker News top stories

Top story ids resolved to titles, scores and links.

Source: [hacker-news.firebaseio.com](https://github.com/HackerNews/API) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 hackernews.py --limit 5
python3 hackernews.py --limit 5 --json
```



## Library

```python
from hackernews import get_top_stories

data = get_top_stories(limit=5)
```

## Output shape

```json
{
  "stories": [{"id": 0, "title": "...", "by": "<USER>", "score": 0, "url": "...", "time": 0}]
}
```
