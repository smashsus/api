# archive

Index of **unofficial data endpoints** — scraped, internal, or undocumented endpoints that need no official API key.

`unofficial-endpoints.json` is strictly scraped/internal endpoints. The adjacent `keyless-apis.*` registry also tracks free keyless services (Open-Meteo, Wikipedia, etc.) and rejected/dead candidates for reference.

## Files

- [`unofficial-endpoints.json`](unofficial-endpoints.json) — scraped/internal endpoints, 15 entries
- [`unofficial-endpoints.csv`](unofficial-endpoints.csv) — spreadsheet-friendly flat view
- [`by-category/*.md`](by-category/) — category indexes
- [`keyless-apis.json`](keyless-apis.json) / [`keyless-apis.csv`](keyless-apis.csv) — merged keyless registry, 140 entries (100 live, 24 rejected, 8 dead, 3 unverified, 3 down, 1 degraded, 1 catalog-only); live rows re-probed 2026-12-27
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

`keyless-apis.json` merges the 2026-12-19 v1 snapshot, the 79-row v2 snapshot, and two live probe batches on 2026-12-27 (AI/MCP/search + general-purpose data endpoints). **140 entries, 100 live.**

| Category | Rows | Live | Live examples |
|---|---:|---:|---|
| mcp-search | 16 | 16 | Exa, Parallel (x2), Keenable, AnySearch, Firecrawl, You.com, Tavily, FreeSerp, Sodeom, Puri.li, SCOUTS-AI, Context7, DeepWiki, GitMCP, Hugging Face |
| llm | 15 | 12 | Pollinations, Kilo (current + legacy), OVHcloud, AI Horde, LLM7, Free.ai, BlockRun, APIsFreeLLM, ChatJimmy, GrexLabs, Vireonix |
| search-rest | 6 | 6 | FreeSerp, Sodeom, Puri.li, SCOUTS-AI, Keenable, Tavily keyless |
| search | 4 | 3 | DDG Instant Answer, HN Algolia, GrexLabs Search |
| finance | 8 | 6 | Binance ticker, CoinGecko price, DexScreener, GeckoTerminal, Frankfurter FX, open.er-api FX |
| dev | 6 | 6 | npm registry, PyPI JSON, crates.io, NuGet, GitHub REST, Docker Hub |
| network | 6 | 5 | ipinfo.io, ipwho.is, Google Public DNS JSON, RDAP, urlscan.io |
| image | 5 | 5 | Pollinations Image, DiceBear, QR Server, QuickChart, Memegen |
| geo | 5 | 4 | Nominatim, Photon, OSRM demo, Open-Meteo geocoding |
| weather | 5 | 5 | Open-Meteo (forecast, air quality, archive), wttr.in, Sunrise-Sunset |
| reference | 5 | 5 | Free Dictionary, Datamuse, Open Library, StackExchange, Urban Dictionary |
| data | 5 | 3 | World Bank, Genderize, Agify |
| fun | 4 | 4 | Cat Facts, Dog CEO, Open Trivia DB, Advice Slip |
| scrape | 3 | 3 | Jina Reader, markdown.new, Microlink |
| translate | 3 | 1 | MyMemory |
| tts | 3 | 3 | Google Translate TTS, StreamElements, OVHcloud Riva |
| decision | 2 | 2 | HAL-X SystemOne, AI Sense Decide |
| media | 2 | 2 | IMDb suggestion, Lorem Picsum |
| news | 2 | 2 | Google News RSS, Hacker News Firebase |
| science | 2 | 2 | Crossref, NCBI E-utilities (PubMed) |
| classify / embedding / knowledge / time / test data | 1 each | 1 each | classifier.dev, OVHcloud Embeddings, Wikipedia summary, timeapi.io, Random User |
| llm-rejected | 23 | 0 | auth-required / blocked / dead candidates |
| other-rejected | 3 | 0 | dead / unverified |
| proxy | 2 | 0 | AllOrigins, CodeTabs (Cloudflare down) |

Live entries that were WAF-blocked, upstream-errored, or rate-limited during the 2026-12-27 re-probe keep `status: live` (verified earlier in the same session) and record the exact `live_check.http` (Agify 429, Genderize 429, HAL-X 502, OVHcloud 429, GrexLabs 403, You.com MCP 403, Tavily REST 429).

Each entry keeps `base_url`, `endpoint`, `auth`, `example`, `description`, original `tested` note, normalized `status` (+ `raw_status`), `source_url`, and `live_check` (`date`, `http`, `content_type`).

### Where the endpoints came from

- `https://freeapi.zafk.ru/data/providers.json` — 467-service free AI catalog (discovery only; most require keys, not included)
- `https://stillworks.supercapybara.com/api/llm/up` — live anonymous LLM verifier (5 base providers, all already listed)
- direct probes of undocumented/keyless endpoints across finance, crypto, geo, weather, reference, science, dev tooling, network, news, fun, data
- MCP initialize probes against 16 Streamable-HTTP MCP servers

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
