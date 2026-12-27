# Meow Facts

Random cat facts from MeowFacts.

Source: [meowfacts.herokuapp.com](https://github.com/wh-iterabb-it/meowfacts) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 meowfacts.py --count 1
python3 meowfacts.py --count 1 --json
```



## Library

```python
from meowfacts import get_meow_facts

data = get_meow_facts(count=1)
```

## Output shape

```json
{
  "data": ["<FACT>"]
}
```
