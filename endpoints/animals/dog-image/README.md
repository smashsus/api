# Random dog image

Random dog photo from the Dog CEO dataset.

Source: [dog.ceo](https://dog.ceo/dog-api/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 dogceo.py
python3 dogceo.py --json
```



## Library

```python
from dogceo import get_random_image

data = get_random_image()
```

## Output shape

```json
{
  "message": "https://images.dog.ceo/breeds/.../dog.jpg",
  "status": "success"
}
```
