# archive

Index of **unofficial data endpoints** — scraped, internal, or undocumented endpoints that need no official API key.

Out of scope: official documented public APIs (Open-Meteo, GitHub, public-apis directories, etc.). If it has a public developer portal and a documented keyless API, it does not belong here.

## Files

- [`unofficial-endpoints.json`](unofficial-endpoints.json) — scraped/internal endpoints, 15 entries
- [`unofficial-endpoints.csv`](unofficial-endpoints.csv) — spreadsheet-friendly flat view
- [`by-category/*.md`](by-category/) — category indexes
- [`keyless-apis.json`](keyless-apis.json) / [`keyless-apis.csv`](keyless-apis.csv) — keyless API snapshot (28 rows: 18 live, 10 rejected/dead/catalog-only; all 18 live entries re-checked 2026-12-27)
- [`validate.py`](validate.py) — schema and link check for both registries

## Coverage

| Category | Entries |
|---|---:|
| finance | 5 |
| media | 3 |
| rail | 2 |
| ecommerce | 1 |
| reference | 1 |
| search | 1 |
| translate | 1 |
| utilities | 1 |

15 endpoints total; 13 have runnable clients under `endpoints/` (two are scrape-only HTML entries waiting for a parser).

## Keyless registry

`keyless-apis.json` holds the keyless AI/search/media/utility snapshot from `keyless-apis.csv` (snapshot 2026-12-19):

| Category | Rows | Live | Notes |
|---|---:|---:|---|
| llm | 7 | 7 | Pollinations, Kilo, OVHcloud, AI Horde, LLM7, Free.ai, BlockRun |
| image | 3 | 3 | Pollinations Image, DiceBear, QR Server |
| tts | 2 | 2 | Google Translate TTS (unofficial), StreamElements |
| search | 2 | 2 | DuckDuckGo Instant Answer, HN Algolia |
| translate | 1 | 1 | MyMemory |
| scrape | 1 | 1 | Jina Reader |
| weather | 1 | 1 | Open-Meteo |
| knowledge | 1 | 1 | Wikipedia REST summary |
| other | 10 | 0 | rejected / auth required / dead / down / catalog-only |

Each entry keeps `base_url`, `endpoint`, `auth`, `example`, `description`, original `tested` note, normalized `status`, and `live_check` (`date`, `http`, `content_type`) where re-probed.

## Entry schema

```json
{
  "id": "railmitra-pnr-status",
  "service": "RailMitra",
  "category": "rail",
  "kind": "html-scrape | internal-json-api | signalr-websocket | internal-text-endpoint",
  "method": "GET | POST | WS",
  "url": "https://example.com/path?param={param}",
  "auth": "none",
  "format": "json | html | text | signalr-json",
  "description": "what it answers",
  "params": {"param": "meaning"},
  "notes": "how it was found, quirks, limits",
  "client": "endpoints/<category>/<slug>/<file> or null",
  "verified": "YYYY-MM-DD",
  "status": "live | stale | dead"
}
```

## Rules

- No API keys, no private account tokens, no real user data in entries or fixtures.
- Every entry must be verified live on the date recorded in `verified`; update or mark `stale` when it breaks.
- Unofficial endpoints are third-party and can change without notice. Clients live in standalone directories and fail loudly when the shape changes.

## Validate

```bash
python3 archive/validate.py
```
