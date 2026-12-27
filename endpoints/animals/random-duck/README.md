# Random duck

Random duck image URL.

Source: [random-d.uk](https://random-d.uk/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 randomduck.py
python3 randomduck.py --json
```



## Library

```python
from randomduck import get_random_duck

data = get_random_duck()
```

## Output shape

```json
{
  "message": "Powered by random-d.uk",
  "url": "https://random-d.uk/api/<FILE>.jpg"
}
```
