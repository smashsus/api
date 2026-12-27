# Current weather (wttr.in)

Current weather for a place name.

Source: [wttr.in](https://wttr.in/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 wttr.py <LOCATION>
python3 wttr.py <LOCATION> --json
```



## Library

```python
from wttr import get_weather

data = get_weather("<LOCATION>")
```

## Output shape

```json
{
  "current_condition": [
    {"temp_C": "0", "weatherDesc": [{"value": "Sunny"}]}
  ]
}
```
