# Random advice

Random short advice from Advice Slip.

Source: [adviceslip.com](https://api.adviceslip.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 adviceslip.py
python3 adviceslip.py --json
```



## Library

```python
from adviceslip import get_advice

data = get_advice()
```

## Output shape

```json
{"slip": {"id": 0, "advice": "..."}}
```
