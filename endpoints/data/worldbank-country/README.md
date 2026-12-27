# World Bank country

World Bank country metadata and indicators.

Source: [api.worldbank.org](https://datahelpdesk.worldbank.org/knowledgebase/articles/898590) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 worldbank.py <COUNTRY_CODE>
python3 worldbank.py <COUNTRY_CODE> --json
```



## Library

```python
from worldbank import get_country

data = get_country("<COUNTRY_CODE>")
```

## Output shape

```json
[
  {"page": 1, "pages": 1, "total": 1},
  [{"id": "<CODE>", "name": "<COUNTRY>", "region": {"value": "..."}}]
]
```
