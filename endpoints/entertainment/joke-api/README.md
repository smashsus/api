# JokeAPI

Random joke from a category.

Source: [jokeapi.dev](https://jokeapi.dev/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 jokeapi.py --category Programming
python3 jokeapi.py --category Programming --json
```



## Library

```python
from jokeapi import get_joke

data = get_joke("Any")
```

## Output shape

```json
{
  "error": false,
  "category": "Programming",
  "type": "single",
  "joke": "..."
}
```
