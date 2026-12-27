# api

Small, dependency-free clients for public REST / JSON endpoints, grouped by category, plus a multi-source catalog of public APIs.

## Layout

```
catalog/                 # merged catalog + per-source snapshots (see catalog/README.md)
endpoints/
├── ai/                  # pollinations-models, llm7-models, ai-horde-models
├── animals/             # cat-fact, dog-image, random-fox, cat-as-a-service, http-dog, random-dog, random-duck, dog-api-breeds, meow-facts
├── books/               # open-library-search, open-library-isbn
├── calendar/            # on-this-day, open-holidays
├── data/                # wikipedia-summary, worldbank-country, httpbin, jsonplaceholder
├── development/         # dictionary, github-user, stackexchange-search
├── entertainment/       # open-trivia-db, pokemon, rick-and-morty, tvmaze-search, joke-api
├── finance/             # frankfurter, coingecko-price, coinbase-spot
├── food/                # meal-db-random, cocktail-db-search, open-food-facts
├── fun/                 # advice-slip, useless-facts, bored-api
├── geocoding/           # zippopotam, ipwho
├── health/              # icd10-codes
├── jobs/                # remotive
├── music/               # itunes-search
├── news/                # hacker-news
├── openapi/             # apis-guru
├── personality/         # agify, genderize, nationalize
├── rail/                # pnr-status, seat-availability
├── science/             # usgs-earthquakes, sunrise-sunset
├── space/               # iss-position, people-in-space
├── transport/           # opendata-ch
└── weather/             # open-meteo, wttr
```

## Categories

| Category | Clients | README |
|---|---:|---|
| [`ai/`](endpoints/ai/) | 3 | Pollinations, LLM7, AI Horde model catalogs |
| [`animals/`](endpoints/animals/) | 9 | cat facts, dog/fox/duck images, HTTP Dog, Meow Facts, Dog API breeds |
| [`books/`](endpoints/books/) | 2 | Open Library search and ISBN lookup |
| [`calendar/`](endpoints/calendar/) | 2 | On This Day events, OpenHolidays countries |
| [`data/`](endpoints/data/) | 4 | Wikipedia, World Bank, HTTP echo, placeholder posts |
| [`development/`](endpoints/development/) | 3 | dictionary, GitHub user, Stack Exchange |
| [`entertainment/`](endpoints/entertainment/) | 5 | trivia, Pokémon, Rick and Morty, TVmaze, jokes |
| [`finance/`](endpoints/finance/) | 3 | FX rates, CoinGecko, Coinbase spot |
| [`food/`](endpoints/food/) | 3 | TheMealDB, TheCocktailDB, Open Food Facts |
| [`fun/`](endpoints/fun/) | 3 | advice, useless facts, activities |
| [`geocoding/`](endpoints/geocoding/) | 2 | postal codes, IP geolocation |
| [`health/`](endpoints/health/) | 1 | ICD-10-CM code search |
| [`jobs/`](endpoints/jobs/) | 1 | Remotive remote jobs |
| [`music/`](endpoints/music/) | 1 | iTunes song search |
| [`news/`](endpoints/news/) | 1 | Hacker News top stories |
| [`openapi/`](endpoints/openapi/) | 1 | APIs.guru directory search |
| [`personality/`](endpoints/personality/) | 3 | Agify, Genderize, Nationalize |
| [`rail/`](endpoints/rail/) | 2 | PNR status, seat availability |
| [`science/`](endpoints/science/) | 2 | USGS earthquakes, sunrise/sunset |
| [`space/`](endpoints/space/) | 2 | ISS position, people in space |
| [`transport/`](endpoints/transport/) | 1 | Swiss public transport stops |
| [`weather/`](endpoints/weather/) | 2 | Open-Meteo, wttr.in |

56 clients total; every client under `endpoints/` is standalone and was exercised against its live endpoint on 2026-12-27.

## Catalog

[`catalog/`](catalog/) aggregates **five independent sources**, not one list:

| Source | Snapshot | Notes |
|---|---:|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | 2,849 (1,360 no-auth+HTTPS) | full table + filtered view |
| [public-api-lists/public-api-lists](https://github.com/public-api-lists/public-api-lists) | 127 (72 no-auth+HTTPS) | auth + HTTPS annotations |
| [n0shake/Public-APIs](https://github.com/n0shake/Public-APIs) | 481 | open-source / paid / unknown, no auth column |
| [APIs.guru openapi-directory](https://github.com/APIs-guru/openapi-directory) | 2,529 | OpenAPI spec metadata, all auth kinds |
| local keyless-apis snapshot | 79 | keyless AI/search/utility endpoints |

Merged `catalog/noauth-https.json` / `.csv`: **1,396** unique entries (public-api-lists 72, 36 also in public-apis). Each row carries a `sources` list.

## Archive

[`archive/`](archive/) holds the unfiltered dump of everything: **5,872 unique API entries** across all five sources and all auth types.

- `archive/all-apis.json` / `.csv` — merged rows with `host`, `auth`, `https`, `category`, `description`, `sources`, plus `swagger_url`, `endpoint`, `access`, etc.
- `archive/by-source/*.md` — readable per-source indexes (2,849 + 127 + 481 + 2,529 + 79 source rows)
- `archive/query.py` — local search: `python3 archive/query.py weather --limit 20` or `--auth No --category Finance`

Refresh everything with `python3 catalog/refresh.py` (rebuilds catalog + archive).

## Rules

- No API keys. Python 3.10+ stdlib only (rail seat-availability uses Node 22+ built-in `WebSocket` / `fetch`).
- **No real data in the repo**: no real PNRs, phone numbers, names, tickets, or journey details in code, docs, fixtures or commits. Examples use placeholders only.
- One endpoint per directory: a client, a short README (source, inputs, output), no cross-directory coupling.
- Third-party endpoints are not guaranteed: they can change paths, add auth, rate-limit, or disappear. Report/update the client when that happens.
