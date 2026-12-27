# Google autocomplete suggestions

Query autocomplete list from Google's internal suggest endpoint. Unofficial endpoint — not a documented public API.

- Source: https://suggestqueries.google.com/complete/search?client=firefox&q={query}
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 googlesuggest.py python
python3 googlesuggest.py python --json
```



## Library

```python
from googlesuggest import get_suggestions

data = get_suggestions("python")
```

## Output shape

```json
{
  "query": "python",
  "suggestions": ["python compiler", "python", "..."]
}
```
