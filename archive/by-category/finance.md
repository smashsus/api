# finance

| ID | Service | Method | Endpoint | Auth | Format | Client |
|---|---|---|---|---|---|---|
| `tradingview-scanner` | TradingView | POST | `https://scanner.tradingview.com/{market}/scan` | none | json | [`tradingview.py`](../../endpoints/finance/tradingview-scan/tradingview.py) |
| `groww-live-price` | Groww | GET | `https://groww.in/v1/api/stocks_data/v1/tr_live_prices/exchange/{exchange}/segment/{segment}/{symbol}/latest` | none | json | [`groww.py`](../../endpoints/finance/groww-quote/groww.py) |
| `tickertape-search` | Tickertape | GET | `https://api.tickertape.in/search?text={query}` | none | json | [`tickertape.py`](../../endpoints/finance/tickertape-search/tickertape.py) |
| `coinmarketcap-listing` | CoinMarketCap | GET | `https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listing?limit={limit}` | none | json | [`coinmarketcap.py`](../../endpoints/finance/coinmarketcap-listing/coinmarketcap.py) |
| `nse-all-indices` | NSE India | GET | `https://www.nseindia.com/api/allIndices` | none | json | [`nseindices.py`](../../endpoints/finance/nse-all-indices/nseindices.py) |
