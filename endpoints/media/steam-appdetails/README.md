# Steam store app details

Store metadata for a Steam app id from the storefront's internal appdetails endpoint. Unofficial endpoint — not a documented public API.

- Source: https://store.steampowered.com/api/appdetails?appids={appid}
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 steam.py 730
python3 steam.py 730 --json
```



## Library

```python
from steam import get_app_details

data = get_app_details(730)
```

## Output shape

```json
{
  "type": "game",
  "name": "<APP>",
  "steam_appid": 0,
  "is_free": true,
  "short_description": "...",
  "developers": ["..."]
}
```
