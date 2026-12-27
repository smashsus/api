# Cat fact

Random cat fact.

Source: [catfact.ninja](https://catfact.ninja/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 catfact.py
python3 catfact.py --json
```



## Library

```python
from catfact import get_fact

data = get_fact()
```

## Output shape

```json
{
  "fact": "A short cat fact.",
  "length": 42
}
```
