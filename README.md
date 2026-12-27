# api

Index of **unofficial data endpoints** — internal, undocumented, or scraped endpoints that work without an official API key — plus standalone clients for the verified ones.

Official documented public APIs are not the target; only unofficial endpoints belong here.

## Layout

```
archive/                  # unofficial endpoint registry
├── unofficial-endpoints.json / .csv
├── by-category/*.md
└── validate.py
endpoints/
├── finance/              # tradingview-scan, groww-quote, tickertape-search, coinmarketcap-listing, nse-all-indices
├── media/                # steam-appdetails, imdb-suggest
├── rail/                 # pnr-status (RailMitra), seat-availability (eRail SignalR)
├── reference/            # urban-dictionary
├── search/               # google-suggest
├── translate/            # google-translate
└── utilities/            # cloudflare-trace
```

## Endpoints

| Category | Clients | README |
|---|---:|---|
| [`finance/`](endpoints/finance/) | 5 | TradingView scanner, Groww live price, Tickertape search, CoinMarketCap data-api, NSE all indices |
| [`media/`](endpoints/media/) | 2 | Steam appdetails, IMDb suggestion |
| [`rail/`](endpoints/rail/) | 2 | RailMitra PNR status, eRail seat availability |
| [`reference/`](endpoints/reference/) | 1 | Urban Dictionary define |
| [`search/`](endpoints/search/) | 1 | Google autocomplete suggestions |
| [`translate/`](endpoints/translate/) | 1 | Google Translate via clients5 |
| [`utilities/`](endpoints/utilities/) | 1 | Cloudflare `cdn-cgi/trace` |

13 clients total; all were exercised against their live endpoints on 2026-12-27.

## Archive

Two registries live under [`archive/`](archive/):

1. **`unofficial-endpoints.json`** — 15 verified scraped/internal endpoints across 8 categories:
   - 13 map to clients under `endpoints/`; 2 are scrape-only HTML entries (`youtube-search-html`, `flipkart-search-html`)
   - each entry records service, kind (`html-scrape`, `internal-json-api`, `signalr-websocket`, `internal-text-endpoint`), method, URL template, auth (`none`), format, params, notes, client path, verified date and status

2. **`keyless-apis.json` / `.csv`** — tagged keyless registry, 211 entries:
   - **143 live** entries across `api_class`: `official-public` 74, `unofficial-service` 23, `html-scrape` 16, `mcp` 16, `internal-undocumented` 14 — all probed 2026-12-27
   - **internal/shadow APIs**: BSE scrip data, CoinMarketCap global metrics + detail, Tickertape stock search, Steam store search, IMDb suggestion, Swiggy dapi, Zomato webroutes, Amazon completion, Bing/DDG autosuggest, Urban Dictionary, Google Translate TTS
   - **scraper targets**: Amazon, Myntra, BigBasket, OLX, MagicBricks, Justdial, Letterboxd, GitHub Trending, HN, Wikipedia HTML, old.reddit, Ola + scrape-to-markdown services
   - 68 non-live entries kept with reasons (rejected 52, dead 8, unverified 3, down 3, degraded 1, catalog-only 1)
   - includes `api_class`, `base_url`, `endpoint`, `auth`, `example`, limits notes, `raw_status`, `source_url`, `live_check`

Run `python3 archive/validate.py` to check both registries.

## Rules

- No API keys, cookies, or private tokens. If an endpoint needs auth beyond a plain request, it doesn't belong here.
- **No real data in the repo**: no real PNRs, phone numbers, names, tickets, journey or account data. Examples use placeholders only.
- One endpoint per directory: a client, a short README (source, inputs, output), no cross-directory coupling.
- Every archive entry must be verified live on its `verified` date; update or mark `stale` when a third-party endpoint changes.
- Unofficial endpoints are not guaranteed: they can change paths, add auth, rate-limit, or disappear.
