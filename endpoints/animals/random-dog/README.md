# Random dog (random.dog)

Random dog image or video URL.

Source: [random.dog](https://random.dog/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 randomdog.py
python3 randomdog.py --json
```



## Library

```python
from randomdog import get_random_dog

data = get_random_dog()
```

## Output shape

```json
{
  "fileSizeBytes": 0,
  "url": "https://random.dog/<FILE>"
}
```
