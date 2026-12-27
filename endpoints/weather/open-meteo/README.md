# Current weather (Open-Meteo)

Current temperature and wind at a coordinate.

Source: [open-meteo.com](https://open-meteo.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 openmeteo.py <LAT> <LON>
python3 openmeteo.py <LAT> <LON> --json
```



## Library

```python
from openmeteo import get_current

data = get_current(<LAT>, <LON>)
```

## Output shape

```json
{
  "latitude": 0.0,
  "longitude": 0.0,
  "current": {
    "time": "YYYY-MM-DDTHH:MM",
    "temperature_2m": 0.0,
    "wind_speed_10m": 0.0
  }
}
```
