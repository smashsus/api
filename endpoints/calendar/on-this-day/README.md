# On this day

Historical events for a month and day.

Source: [byabbe.se](https://byabbe.se/on-this-day/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 byabbe.py 12 27
python3 byabbe.py 12 27 --json
```



## Library

```python
from byabbe import get_events

data = get_events(12, 27)
```

## Output shape

```json
{
  "date": "December 27",
  "wikipedia": "https://wikipedia.org/wiki/December_27",
  "events": [{"year": "0", "description": "..."}]
}
```
