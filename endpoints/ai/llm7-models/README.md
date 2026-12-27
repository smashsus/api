# LLM7 models

Keyless model catalog from LLM7.io.

Source: [api.llm7.io](https://api.llm7.io/v1/models) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 llm7.py
python3 llm7.py --json
```

OpenAI-compatible base URL for chat completions; model list is keyless.

## Library

```python
from llm7 import list_models

data = list_models()
```

## Output shape

```json
{
  "object": "list",
  "data": [{"id": "<MODEL>", "object": "model", "owned_by": "", "model_type": "chat"}]
}
```
