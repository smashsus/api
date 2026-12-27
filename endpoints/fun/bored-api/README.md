# Random activity

Random activity suggestion.

Source: [bored-api.appbrewery.com](https://bored-api.appbrewery.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 boredapi.py
python3 boredapi.py --json
```



## Library

```python
from boredapi import get_activity

data = get_activity()
```

## Output shape

```json
{"activity": "...", "type": "social", "participants": 2, "price": 0.0}
```
