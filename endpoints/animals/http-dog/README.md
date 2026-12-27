# HTTP Dog

Dog image metadata for an HTTP status code.

Source: [http.dog](https://http.dog/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 httpdog.py 404
python3 httpdog.py 404 --json
```



## Library

```python
from httpdog import get_status_dog

data = get_status_dog(404)
```

## Output shape

```json
{
  "status_code": 404,
  "title": "Not Found",
  "url": "https://http.dog/404",
  "image": {"jpg": "https://http.dog/404.jpg"}
}
```
