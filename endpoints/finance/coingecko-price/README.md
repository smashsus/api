# CoinGecko simple price

Crypto prices in a quote currency.

Source: [coingecko.com](https://www.coingecko.com/en/api) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 coingecko.py <COIN_IDS> --vs usd
python3 coingecko.py <COIN_IDS> --vs usd --json
```



## Library

```python
from coingecko import get_prices

data = get_prices("<COIN_IDS>")
```

## Output shape

```json
{
  "bitcoin": {"usd": 0.0}
}
```
