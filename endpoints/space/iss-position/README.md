# ISS position

Live latitude, longitude, altitude and visibility of the ISS.

Source: [wheretheiss.at](https://wheretheiss.at/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 wheretheiss.py
python3 wheretheiss.py --json
```



## Library

```python
from wheretheiss import get_position

data = get_position()
```

## Output shape

```json
{
  "name": "iss",
  "id": 25544,
  "latitude": 0.0,
  "longitude": 0.0,
  "altitude": 0.0,
  "visibility": "daylight"
}
```
