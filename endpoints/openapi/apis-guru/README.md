# APIs.guru directory search

Search the APIs.guru OpenAPI directory by name or description.

Source: [api.apis.guru](https://api.apis.guru/v2/list.json) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 apisguru.py "weather" --limit 5
python3 apisguru.py "weather" --limit 5 --json
```

Directory includes all API kinds; presence does not imply keyless access.

## Library

```python
from apisguru import search_apis

data = search_apis("weather", limit=5)
```

## Output shape

```json
{
  "total": 0,
  "apis": [{"name": "<DOMAIN>", "title": "...", "description": "...", "version": "...", "swagger_url": "...", "spec_page": "..."}]
}
```
