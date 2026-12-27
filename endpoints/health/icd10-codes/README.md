# ICD-10-CM search

Search ICD-10-CM diagnosis codes and names.

Source: [clinicaltables.nlm.nih.gov](https://clinicaltables.nlm.nih.gov/apidoc/icd10cm/v3/doc.html) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 clinicaltables.py cholera --limit 5
python3 clinicaltables.py cholera --limit 5 --json
```



## Library

```python
from clinicaltables import search_codes

data = search_codes("cholera", limit=5)
```

## Output shape

```json
{
  "total": 3,
  "results": [{"code": "A00.9", "name": "Cholera, unspecified"}]
}
```
