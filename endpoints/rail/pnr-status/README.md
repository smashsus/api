# pnr-status

PNR lookup via [RailMitra](https://www.railmitra.com/pnr-status). RailMitra renders the result server-side, so this fetches the page and parses it. Stdlib only.

## CLI

```bash
python3 railmitra.py <PNR>          # human-readable
python3 railmitra.py <PNR> --json   # machine-readable
```

`<PNR>` is a 10-digit number. Nothing is cached or logged.

## Library

```python
from railmitra import get_pnr

data = get_pnr("<PNR>")
print(data["train"], data["stations"][0]["name"])
```

## Output shape

```json
{
  "pnr": "<PNR>",
  "train": "NNNNN TRAIN NAME",
  "chart_status": "Chart Not Prepared | Chart Prepared",
  "duration": "0h 00m",
  "class": "3A",
  "quota": "GN",
  "platform": "NA",
  "journey_date": "DD Mon",
  "stations": [
    {"name": "FROM", "time": "HH.MM", "date": "DD Mon"},
    {"name": "TO", "time": "HH.MM", "date": "DD Mon"}
  ],
  "passengers": [
    {"number": 1, "booking_status": "CNF", "coach": "XX", "current_status": "CNF"}
  ]
}
```

Notes:
- RailMitra is a third-party site (not IRCTC); info is for assistance only. If its HTML changes, `parse_pnr()` needs an update.
- Coach appears when allotted; berth number appears after chart preparation.
- Raises `RailMitraError` when the PNR has no result; `ValueError` for malformed input.
