# catalog

Snapshot of public REST / JSON APIs that advertise **no authentication** and **HTTPS**.

- Source: [public-apis/public-apis](https://github.com/public-apis/public-apis)
- Filter: `Auth = No`, `HTTPS = Yes`
- Snapshot: 2026-12-27, 1,363 entries across 50 categories
- Files:
  - `noauth-https.json` — full metadata (`category`, `name`, `url`, `description`, `auth`, `https`, `cors`)
  - `noauth-https.csv` — same rows, spreadsheet-friendly
  - `refresh.py` — re-fetch upstream README and regenerate both files (stdlib only)

```bash
python3 refresh.py
```

This directory is an index, not a guarantee: third-party endpoints can change paths, add keys, rate-limit, or disappear. The directories under `endpoints/` contain runnable clients for a tested subset.
