# HTTP request echo

Echoes request method, headers, query arguments and origin.

Source: [httpbin.org](https://httpbin.org/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 httpbin.py
python3 httpbin.py --json
```



## Library

```python
from httpbin import get_request_echo

data = get_request_echo()
```

## Output shape

```json
{
  "args": {},
  "headers": {},
  "origin": "<IP>",
  "url": "https://httpbin.org/get"
}
```
