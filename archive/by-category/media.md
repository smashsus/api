# media

| ID | Service | Method | Endpoint | Auth | Format | Client |
|---|---|---|---|---|---|---|
| `steam-appdetails` | Steam | GET | `https://store.steampowered.com/api/appdetails?appids={appid}` | none | json | [`steam.py`](../../endpoints/media/steam-appdetails/steam.py) |
| `imdb-suggestion` | IMDb | GET | `https://v3.sg.media-imdb.com/suggestion/x/{query}.json` | none | json | [`imdb.py`](../../endpoints/media/imdb-suggest/imdb.py) |
| `youtube-search-html` | YouTube | GET | `https://www.youtube.com/results?search_query={query}` | none | html | — |
