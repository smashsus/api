# Tickertape stock search

Stock search from Tickertape's internal search API. Unofficial endpoint — not a documented public API.

- Source: https://api.tickertape.in/search?text={query}
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 tickertape.py "infy"
python3 tickertape.py "infy" --json
```



## Library

```python
from tickertape import search_stocks

data = search_stocks("infy")
```

## Output shape

```json
{
  "total": 1,
  "stocks": [{"ticker": "INFY", "name": "Infosys Ltd", "type": "stock", "sector": "...", "slug": "..."}]
}
```
