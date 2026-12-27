# Wikipedia summary

Page summary and thumbnail from Wikipedia REST API.

Source: [en.wikipedia.org](https://en.wikipedia.org/api/rest_v1/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 wikipedia.py <TITLE>
python3 wikipedia.py <TITLE> --json
```



## Library

```python
from wikipedia import get_summary

data = get_summary("<TITLE>")
```

## Output shape

```json
{
  "type": "standard",
  "title": "<TITLE>",
  "extract": "...",
  "content_urls": {"desktop": {"page": "..."}}
}
```
