# catalog

Multi-source index of public REST / JSON APIs. Built on 2026-12-27.

## Sources

| Source | Rows | File | What it means |
|---|---:|---|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 2,849 (1,360 no-auth+HTTPS) | `sources/public-apis-all.json`, `sources/public-apis.json` | Full table + filtered no-auth/HTTPS view |
| [public-api-lists/public-api-lists](https://github.com/public-api-lists/public-api-lists) | 127 | `sources/public-api-lists.json` | Full table with auth/HTTPS/CORS annotations |
| [n0shake/Public-APIs](https://github.com/n0shake/Public-APIs) | 481 | `sources/n0shake-public-apis.json` | `access` = open-source / paid / unknown; no auth column |
| [APIs.guru openapi-directory](https://github.com/APIs-guru/openapi-directory) | 2,529 | `sources/apisguru-openapi.json` | OpenAPI spec metadata for all listed APIs, any auth |
| local keyless-apis snapshot | 79 | `sources/keyless-apis.json` | Keyless AI, search and utility endpoints |

## Merged files

- `noauth-https.json` — 1,396 unique entries advertised as no-auth + HTTPS from public-apis (1,360) and public-api-lists (72 no-auth+HTTPS); 36 APIs appear in both. Each row has a `sources` array.
- `noauth-https.csv` — same rows, `sources` joined with `;`.
- `refresh.py` — re-fetch the four network sources and rebuild everything except `sources/keyless-apis.json` (curated local snapshot).

```bash
python3 refresh.py
```

## Caveats

- This is an index, not a guarantee: third-party endpoints can change paths, add keys, rate-limit, or disappear.
- `n0shake` and `APIs.guru` rows do not certify keyless access; they are directory metadata kept for coverage.
- Runnable clients for a tested subset live under `endpoints/`.
- Every entry from every source (all auth types, unfiltered) is archived in [`../archive/`](../archive/) — currently 5,872 unique entries.
