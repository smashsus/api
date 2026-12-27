# AI Horde models

Keyless model catalog from AI Horde's OpenAI-compatible endpoint.

Source: [oai.aihorde.net](https://aihorde.net/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 aihorde.py
python3 aihorde.py --json
```



## Library

```python
from aihorde import list_models

data = list_models()
```

## Output shape

```json
{
  "object": "list",
  "data": [{"id": "<MODEL>", "object": "model", "owned_by": "aihorde"}]
}
```
