# archive

Unfiltered archive of every API directory entry collected from 5 independent sources.
Built 2026-12-27.

## Totals

| Source | Entries | Raw snapshot | Readable index |
|---|---:|---|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 2,849 | `catalog/sources/public-apis-all.json` | [`by-source/public-apis.md`](by-source/public-apis.md) |
| [public-api-lists/public-api-lists](https://github.com/public-api-lists/public-api-lists) | 127 | `catalog/sources/public-api-lists.json` | [`by-source/public-api-lists.md`](by-source/public-api-lists.md) |
| [n0shake/Public-APIs](https://github.com/n0shake/Public-APIs) | 481 | `catalog/sources/n0shake-public-apis.json` | [`by-source/n0shake-public-apis.md`](by-source/n0shake-public-apis.md) |
| [APIs.guru openapi-directory](https://github.com/APIs-guru/openapi-directory) | 2,529 | `catalog/sources/apisguru-openapi.json` | [`by-source/apisguru-openapi.md`](by-source/apisguru-openapi.md) |
| keyless-apis local snapshot | 79 | `catalog/sources/keyless-apis.json` | [`by-source/keyless-apis.md`](by-source/keyless-apis.md) |

## Merged archive

- [`all-apis.json`](all-apis.json) — 5,872 unique entries across all sources, with `sources`, `host`, `auth`, `https`, `category`, `description`, plus per-source extras (`swagger_url`, `endpoint`, `access`, …)
- [`all-apis.csv`](all-apis.csv) — spreadsheet-friendly flat view of the same rows
- [`query.py`](query.py) — search the archive locally:

```bash
python3 archive/query.py weather --limit 20
python3 archive/query.py --auth No --category Finance --limit 20
python3 archive/query.py --source APIs.guru --json
```

Dedupe key is `(host, name, endpoint)`, so the same API listed by multiple sources is merged and all sources are kept in `sources`.

## Coverage

- Includes **all auth types**, not just keyless: `No`, `apiKey`, `OAuth`, `X-Mashape-Key`, `User-Agent`, unknown, paid and open-source.
- `catalog/noauth-https.json` remains the filtered keyless+HTTPS index.
- Runnable live-tested clients live under `endpoints/`.

## Rebuild

```bash
python3 catalog/refresh.py
```

The `keyless-apis` snapshot is local/static and preserved between refreshes.
