# Pollinations models

Keyless models served by Pollinations.

Source: [text.pollinations.ai](https://github.com/pollinations/pollinations) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 pollinations.py
python3 pollinations.py --json
```

Anonymous lane is rate-limited per IP; model IDs rotate.

## Library

```python
from pollinations import list_models

data = list_models()
```

## Output shape

```json
[
  {"name": "<MODEL>", "description": "...", "reasoning": true, "tier": "anonymous"}
]
```
