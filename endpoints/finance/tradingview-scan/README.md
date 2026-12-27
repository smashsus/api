# TradingView scanner

Quote and scan one symbol from TradingView's internal scanner endpoint. Unofficial endpoint — not a documented public API.

- Source: https://scanner.tradingview.com/{market}/scan (POST, used by the TradingView screener)
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 tradingview.py INFY --exchange NSE
python3 tradingview.py INFY --exchange NSE --json
```



## Library

```python
from tradingview import scan_symbol

data = scan_symbol("INFY")
```

## Output shape

```json
{
  "total": 1,
  "results": [{"symbol": "NSE:INFY", "close": 0.0, "change": 0.0, "volume": 0}]
}
```
