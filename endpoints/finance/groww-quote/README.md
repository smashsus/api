# Groww live price

Live stock quote from Groww's internal `tr_live_prices` endpoint. Unofficial endpoint — not a documented public API.

- Source: https://groww.in/v1/api/stocks_data/v1/tr_live_prices/exchange/{exchange}/segment/{segment}/{symbol}/latest
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 groww.py INFY --exchange NSE
python3 groww.py INFY --exchange NSE --json
```



## Library

```python
from groww import get_live_price

data = get_live_price("INFY")
```

## Output shape

```json
{
  "symbol": "<SYMBOL>",
  "ltp": 0.0,
  "close": 0.0,
  "dayChange": 0.0,
  "dayChangePerc": 0.0,
  "high": 0.0,
  "low": 0.0,
  "volume": 0
}
```
