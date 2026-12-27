# CoinMarketCap data-api listing

Crypto listing from CoinMarketCap's internal `data-api` endpoint. Unofficial endpoint — not a documented public API.

- Source: https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listing
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 coinmarketcap.py --limit 5
python3 coinmarketcap.py --limit 5 --json
```



## Library

```python
from coinmarketcap import list_cryptos

data = list_cryptos(limit=5)
```

## Output shape

```json
{
  "total": 0,
  "items": [
    {"id": 1, "name": "Bitcoin", "symbol": "BTC", "slug": "bitcoin", "cmcRank": 1, "quotes": [{"price": 0.0}]}
  ]
}
```
