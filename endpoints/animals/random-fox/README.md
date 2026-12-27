# Random fox image

Random fox picture.

Source: [randomfox.ca](https://randomfox.ca/floof/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 randomfox.py
python3 randomfox.py --json
```



## Library

```python
from randomfox import get_image

data = get_image()
```

## Output shape

```json
{
  "image": "https://randomfox.ca/images/0.jpg",
  "link": "https://randomfox.ca/?i=0"
}
```
