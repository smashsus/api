# api

Small, dependency-free clients for public REST / JSON endpoints, grouped by category, plus a catalog of keyless HTTPS APIs.

## Layout

```
catalog/                 # 1,363 no-auth HTTPS APIs from public-apis (index)
endpoints/
├── animals/             # cat-fact, dog-image, random-fox
├── books/               # open-library-search, open-library-isbn
├── data/                # wikipedia-summary, worldbank-country, httpbin, jsonplaceholder
├── development/         # dictionary, github-user, stackexchange-search
├── entertainment/       # open-trivia-db, pokemon, rick-and-morty, tvmaze-search, joke-api
├── finance/             # frankfurter, coingecko-price, coinbase-spot
├── food/                # meal-db-random, cocktail-db-search, open-food-facts
├── fun/                 # advice-slip, useless-facts, bored-api
├── geocoding/           # zippopotam, ipwho
├── jobs/                # remotive
├── music/               # itunes-search
├── news/                # hacker-news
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
| [`animals/`](endpoints/animals/) | 3 | cat facts, dog images, fox images |
| [`books/`](endpoints/books/) | 2 | Open Library search and ISBN lookup |
| [`data/`](endpoints/data/) | 4 | Wikipedia, World Bank, HTTP echo, placeholder posts |
| [`development/`](endpoints/development/) | 3 | dictionary, GitHub user, Stack Exchange |
| [`entertainment/`](endpoints/entertainment/) | 5 | trivia, Pokémon, Rick and Morty, TVmaze, jokes |
| [`finance/`](endpoints/finance/) | 3 | FX rates, CoinGecko, Coinbase spot |
| [`food/`](endpoints/food/) | 3 | TheMealDB, TheCocktailDB, Open Food Facts |
| [`fun/`](endpoints/fun/) | 3 | advice, useless facts, activities |
| [`geocoding/`](endpoints/geocoding/) | 2 | postal codes, IP geolocation |
| [`jobs/`](endpoints/jobs/) | 1 | Remotive remote jobs |
| [`music/`](endpoints/music/) | 1 | iTunes song search |
| [`news/`](endpoints/news/) | 1 | Hacker News top stories |
| [`personality/`](endpoints/personality/) | 3 | Agify, Genderize, Nationalize |
| [`rail/`](endpoints/rail/) | 2 | PNR status, seat availability |
| [`science/`](endpoints/science/) | 2 | USGS earthquakes, sunrise/sunset |
| [`space/`](endpoints/space/) | 2 | ISS position, people in space |
| [`transport/`](endpoints/transport/) | 1 | Swiss public transport stops |
| [`weather/`](endpoints/weather/) | 2 | Open-Meteo, wttr.in |

43 clients total; every client under `endpoints/` is standalone and was exercised against its live endpoint on 2026-12-27.

## Catalog

[`catalog/`](catalog/) indexes 1,363 public APIs that advertise `Auth = No` and `HTTPS = Yes`, exported from [public-apis](https://github.com/public-apis/public-apis) to JSON and CSV. Refresh it with `python3 catalog/refresh.py`.

## Rules

- No API keys. Python 3.10+ stdlib only (rail seat-availability uses Node 22+ built-in `WebSocket` / `fetch`).
- **No real data in the repo**: no real PNRs, phone numbers, names, tickets, or journey details in code, docs, fixtures or commits. Examples use placeholders only.
- One endpoint per directory: a client, a short README (source, inputs, output), no cross-directory coupling.
- Third-party endpoints are not guaranteed: they can change paths, add auth, rate-limit, or disappear. Report/update the client when that happens.
