# JSONPlaceholder post

Sample post resource for API testing.

Source: [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 jsonplaceholder.py --id 1
python3 jsonplaceholder.py --id 1 --json
```



## Library

```python
from jsonplaceholder import get_post

data = get_post(1)
```

## Output shape

```json
{
  "userId": 1,
  "id": 1,
  "title": "...",
  "body": "..."
}
```
