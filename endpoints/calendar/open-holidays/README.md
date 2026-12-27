# OpenHolidays countries

Countries supported by the OpenHolidays API.

Source: [openholidaysapi.org](https://www.openholidaysapi.org/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 openholidays.py --language EN
python3 openholidays.py --language EN --json
```



## Library

```python
from openholidays import list_countries

data = list_countries(language="EN")
```

## Output shape

```json
[
  {"isoCode": "AD", "name": [{"language": "EN", "text": "Andorra"}], "officialLanguages": ["CA"]}
]
```
