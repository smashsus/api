# Sunrise and sunset

Sunrise, sunset, solar noon and day length for a coordinate.

Source: [sunrise-sunset.org](https://sunrise-sunset.org/api) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 sunrisesunset.py <LAT> <LON>
python3 sunrisesunset.py <LAT> <LON> --json
```



## Library

```python
from sunrisesunset import get_sun_times

data = get_sun_times(<LAT>, <LON>)
```

## Output shape

```json
{
  "results": {
    "sunrise": "ISO-8601",
    "sunset": "ISO-8601",
    "day_length": 0,
    "status": "OK"
  }
}
```
