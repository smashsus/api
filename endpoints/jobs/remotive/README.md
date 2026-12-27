# Remotive remote jobs

Remote job listings, optionally filtered by search.

Source: [remotive.com](https://remotive.com/api/remote-jobs) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 remotive.py --search "<QUERY>" --limit 5
python3 remotive.py --search "<QUERY>" --limit 5 --json
```



## Library

```python
from remotive import search_jobs

data = search_jobs("<QUERY>", limit=5)
```

## Output shape

```json
{
  "job-count": 0,
  "jobs": [{"id": 0, "title": "...", "company_name": "...", "candidate_required_location": "..."}]
}
```
