# Swiss station search

Public transport stop search (Switzerland).

Source: [transport.opendata.ch](https://transport.opendata.ch/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 opendatach.py <QUERY>
python3 opendatach.py <QUERY> --json
```



## Library

```python
from opendatach import search_stations

data = search_stations("<QUERY>")
```

## Output shape

```json
{"stations": [{"id": "...", "name": "..."}]}
```
