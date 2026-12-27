# Coinbase spot price

Spot price for a currency pair.

Source: [coinbase.com](https://docs.cdp.coinbase.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 coinbase.py --pair BTC-USD
python3 coinbase.py --pair BTC-USD --json
```



## Library

```python
from coinbase import get_spot_price

data = get_spot_price("BTC-USD")
```

## Output shape

```json
{
  "data": {"amount": "0.00", "base": "BTC", "currency": "USD"}
}
```
