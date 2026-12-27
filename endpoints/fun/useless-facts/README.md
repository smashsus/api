# Random useless fact

Random useless fact.

Source: [uselessfacts.jsph.pl](https://uselessfacts.jsph.pl/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 uselessfacts.py
python3 uselessfacts.py --json
```



## Library

```python
from uselessfacts import get_random_fact

data = get_random_fact()
```

## Output shape

```json
{"id": "...", "text": "...", "source": "...", "permalink": "..."}
```
