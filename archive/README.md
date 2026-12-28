# archive

Index of **unofficial data endpoints** — scraped, internal, or undocumented endpoints that need no official API key.

`unofficial-endpoints.json` is strictly scraped/internal endpoints. The adjacent `keyless-apis.*` registry also tracks free keyless services (Open-Meteo, Wikipedia, etc.) and rejected/dead candidates for reference.

## Files

- [`unofficial-endpoints.json`](unofficial-endpoints.json) — scraped/internal endpoints, 15 entries
- [`unofficial-endpoints.csv`](unofficial-endpoints.csv) — spreadsheet-friendly flat view
- [`by-category/*.md`](by-category/) — category indexes
- [`keyless-apis.json`](keyless-apis.json) / [`keyless-apis.csv`](keyless-apis.csv) — merged keyless registry, 290 entries (198 live, 76 rejected, 8 dead, 3 unverified, 3 down, 1 degraded, 1 catalog-only); tagged with `api_class`, live rows probed 2026-12-27/28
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

`keyless-apis.json` merges four live probe batches over the 2026-12-19 v1/v2 snapshots (three on 2026-12-27, one on 2026-12-28). **290 entries, 198 live, 5 `api_class` buckets.**

| `api_class` | Total | Live | What it is |
|---|---:|---:|---|
| `official-public` | 129 | 101 | Documented keyless public API (Open-Meteo, Wikipedia, GitHub, Binance, Coinbase, Kraken, SEC EDGAR, npm, PyPI, USGS, Wayback, …) |
| `unofficial-service` | 49 | 23 | Anonymous/unofficial service or gateway (free LLM lanes, search REST, classifiers, StreamElements TTS) |
| `internal-undocumented` | 44 | 20 | Shadow/internal API used by a site's own frontend, no public docs |
| `html-scrape` | 52 | 38 | Server-rendered HTML scraped instead of JSON |
| `mcp` | 16 | 16 | Streamable-HTTP MCP servers (POST initialize handshake) |

### Internal / undocumented (shadow APIs)

Live verified (2026-12-27) — in `keyless-apis.json`:

| Service | Endpoint | Notes |
|---|---|---|
| BSE India scrip data | `GET https://api.bseindia.com/BseIndiaAPI/api/ListOfScripData/w?Scripcode={code}&segment=Equity` | needs `Referer: https://www.bseindia.com/` |
| CoinMarketCap global metrics | `GET https://api.coinmarketcap.com/data-api/v3/global-metrics/quotes/latest` | total mcap, dominance |
| CoinMarketCap coin detail | `GET https://api.coinmarketcap.com/data-api/v3/cryptocurrency/detail?slug={slug}` | per-coin stats/links |
| Tickertape stock search | `GET https://api.tickertape.in/stocks/search?text={query}` | `searchResults` |
| Steam store search | `GET https://store.steampowered.com/api/storesearch/?term={term}&cc=US&l=english` | app ids, prices |
| IMDb suggestion | `GET https://v3.sg.media-imdb.com/suggestion/x/{query}.json` | titles/people |
| Swiggy restaurants | `GET https://www.swiggy.com/dapi/restaurants/list/v5?lat={lat}&lng={lng}&is-seo-homepage-enabled=true&page_type=DESKTOP_WEB_LISTING` | send Referer swiggy.com |
| Zomato web routes | `GET https://www.zomato.com/webroutes/getPage?page_url={path}` | page JSON |
| Amazon completion | `GET https://completion.amazon.com/api/2017/suggestions?...&prefix={q}` | autocomplete |
| Bing autosuggest | `GET https://api.bing.com/osjson.aspx?query={q}` | OpenSearch JSON |
| DuckDuckGo autocomplete | `GET https://duckduckgo.com/ac/?q={q}&type=list` | |
| Urban Dictionary | `GET https://api.urbandictionary.com/v0/define?term={term}` | frontend v0 |
| Google Translate TTS | `GET https://translate.google.com/translate_tts?...&client=tw-ob` | unofficial |
| Pollinations (Classic) | `https://text.pollinations.ai` | legacy host |

`unofficial-endpoints.json` holds the other 15 internal/scraped entries (Groww live price, Tickertape search, TradingView scanner, CoinMarketCap listing, NSE allIndices, Steam appdetails, eRail SignalR, RailMitra PNR scrape, YouTube/Flipkart scrape targets).

Rejected internal probes (reachable or documented shape, blocked/changed 2026-12-27): Moneycontrol pricefeed (200 JSON error on key), TradingView symbol search (403), TradingView news (400), ET Markets (503), Naukri jobapi (400, needs App Id/SystemId), IMDb GraphQL (403), Myntra gateway (401), Steam appreviews JSON (returns HTML), Groww global search (400), Screener.in (404), Reddit JSON (403), Twitter syndication (403), Instagram web_profile (429).

### Scraper targets

Live verified HTML (plus `youtube-search-html` and `flipkart-search-html` in `unofficial-endpoints.json`):

- Amazon.in `/s?k={q}`, Myntra `/{category}`, BigBasket `/ps/?q={q}`, OLX `/items/q-{q}`, MagicBricks search, Justdial `/{city}/{query}`, Letterboxd `/search/film/{q}/`, GitHub Trending, Hacker News front page, Wikipedia article HTML, old.reddit listing HTML, Ola home
- Scrape-to-markdown services (`scrape` category): Jina Reader, markdown.new, Microlink

Bot-challenged on 2026-12-27 (recorded rejected): IMDb search (202), DuckDuckGo HTML + Lite (202), Goodreads (202), Practo (403), 99acres (400).

### Extra official keyless added in the third batch

AniList GraphQL, Kitsu, OpenAlex, Europe PMC, arXiv, TVmaze, USGS earthquakes, RainViewer, MET Norway, ip-api, Wayback availability + CDX, Internet Archive search, Open-Meteo flood, YouTube/SoundCloud/Spotify/Vimeo/TikTok oEmbed, Coinbase spot, Kraken ticker.

Rejected in the same batch: Bluesky public search (403), Google Books (429), Semantic Scholar (429), SpaceX (522), Jikan (timeout), Gutendex (timeout), MangaDex (HTML not JSON).

### Batch 4 (probed 2026-12-28)

**Internal / shadow APIs added live:**
- `cnbc-quote` — `quote.cnbc.com/quote-html-webservice/restQuote/...&output=json` (CNBC internal quotes)
- `nse-market-status` — `nseindia.com/api/marketStatus` (session cookies + Referer)
- `nse-top-gainers` — `nseindia.com/api/live-analysis-variations?index=gainers` (session cookies + Referer)
- `nse-corporate-announcements` — `nseindia.com/api/corporate-announcements?index=equities` (session cookies + Referer)
- `jiosaavn-autocomplete` — `jiosaavn.com/api.php?__call=autocomplete.get&...` (JSON served as text/html)
- `jiosaavn-search` — `jiosaavn.com/api.php?__call=search.getResults&...`

Rejected internal: Groww all_indices (502), BSE IndexData (HTML), Flipkart search-suggestions (410), BigBasket listing-svc (403), ConfirmTkt schedule (404), IRCTC trainlist (200 empty body), Gaana apiv2 (404), Crunchyroll discover search (401), CoinMarketCap quotes/latest (404), Shopify `products.json` (429/403).

**Scraper targets added live:** Bing search, Mojeek, Marginalia, Ajio, Nykaa, Croma, Tata CLiQ, Decathlon India, Best Buy, Naukri, Foundit, AmbitionBox, Rotten Tomatoes, Metacritic, MyAnimeList, Finviz, Groww / Moneycontrol / Tickertape stock pages, RedBus home, Quikr home, Domino's India home.

Rejected scrape targets: Google Finance ("Verifying..." interstitial), Yahoo Search (500), Brave Search (429 captcha), Indeed India (403), Medium tag (connection reset), MakeMyTrip (timeout), BookMyShow (CF 403), eBay (403).

**Official keyless added live:** SEC EDGAR submissions, Swiss transport opendata.ch, Transitous geocode, Zippopotam US, BBC News RSS, Indian Express RSS, Product Hunt Atom, GitHub releases Atom, Lemmy post list, Openverse images, OSV query, CIRCL CVE, NIST NVD, npm downloads, pypistats, GitHub repo search, iTunes Search, YouTube channel RSS, HN RSS, Lobsters RSS, Stack Overflow feeds, Wikimedia Commons API, Wikidata SPARQL, Open-Meteo marine, OpenSky states, DEV.to articles, MusicBrainz.

Rejected: Mastodon public timeline (422 auth), Nager.Date (204), Open Food Facts (timeout), Reddit RSS (404), Zippopotam India (404), DB transport.rest (DNS), Shopify products.json (429/403).

Each entry keeps `api_class`, `base_url`, `endpoint`, `auth`, `example`, `description`, `tested`, `status` (+ `raw_status`), `source_url`, and `live_check` (`date`, `http`, `content_type`). Live rows that rate-limit or WAF-block from a given IP keep `status: live` and record the exact `live_check.http`.

### Where the endpoints came from

- live probes of frontend/network endpoints for Indian finance, food, ecommerce, search and media sites
- `https://freeapi.zafk.ru/data/providers.json` — 467-service free AI catalog (discovery only)
- `https://stillworks.supercapybara.com/api/llm/up` — live anonymous LLM verifier
- direct probes across finance, crypto, geo, weather, science, dev tooling, network, news, reference, data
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
