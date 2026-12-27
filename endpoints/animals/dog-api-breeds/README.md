# Dog API breeds

Dog breed list from dogapi.dog.

Source: [dogapi.dog](https://dogapi.dog/docs/api-v2) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 dogapi.py --limit 5
python3 dogapi.py --limit 5 --json
```



## Library

```python
from dogapi import list_breeds

data = list_breeds(limit=5)
```

## Output shape

```json
{
  "data": [{
    "id": "<UUID>",
    "type": "breed",
    "attributes": {"name": "<BREED>", "description": "..."}
  }]
}
```
