# Cat as a Service

Random cat photo metadata from Cataas.

Source: [cataas.com](https://cataas.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 cataas.py
python3 cataas.py --json
```



## Library

```python
from cataas import get_random_cat

data = get_random_cat()
```

## Output shape

```json
{
  "id": "<ID>",
  "tags": ["cute"],
  "mimetype": "image/jpeg",
  "url": "https://cataas.com/cat/<ID>"
}
```
