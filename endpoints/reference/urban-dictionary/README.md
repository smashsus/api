# Urban Dictionary define

Slang definitions from Urban Dictionary's undocumented JSON endpoint. Unofficial endpoint — not a documented public API.

- Source: https://api.urbandictionary.com/v0/define?term={term}
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 urbandictionary.py hello --limit 1
python3 urbandictionary.py hello --limit 1 --json
```



## Library

```python
from urbandictionary import define

data = define("hello", limit=1)
```

## Output shape

```json
{
  "results": [{"word": "...", "definition": "...", "example": "...", "thumbs_up": 0, "thumbs_down": 0, "permalink": "..."}]
}
```
