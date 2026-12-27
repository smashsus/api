# Frankfurter exchange rates

Latest ECB exchange rates for a base currency.

Source: [frankfurter.app](https://www.frankfurter.app/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 frankfurter.py --base USD
python3 frankfurter.py --base USD --json
```



## Library

```python
from frankfurter import get_rates

data = get_rates("USD")
```

## Output shape

```json
{
  "amount": 1.0,
  "base": "USD",
  "date": "YYYY-MM-DD",
  "rates": {"INR": 0.0}
}
```
