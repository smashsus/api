# USGS earthquakes

Recent earthquakes from a USGS summary feed.

Source: [earthquake.usgs.gov](https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 usgs.py --feed 4.5_day
python3 usgs.py --feed 4.5_day --json
```



## Library

```python
from usgs import get_feed

data = get_feed("<FEED>")
```

## Output shape

```json
{
  "type": "FeatureCollection",
  "features": [{"properties": {"mag": 0.0, "place": "Example"}}]
}
```
