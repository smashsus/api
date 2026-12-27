# NSE India all indices

NSE India index snapshot from the site's internal `api/allIndices` endpoint. Unofficial endpoint — not a documented public API.

- Source: https://www.nseindia.com/api/allIndices (browser session endpoint)
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 nseindices.py
python3 nseindices.py --json
```

NSE sits behind Akamai and can return 403 for some IPs; browser headers are sent.

## Library

```python
from nseindices import get_indices

data = get_indices()
```

## Output shape

```json
[
  {"index": "NIFTY 50", "last": 0.0, "variation": 0.0, "percentChange": 0.0, "open": 0.0, "high": 0.0, "low": 0.0}
]
```
