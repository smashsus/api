# rail

| ID | Service | Method | Endpoint | Auth | Format | Client |
|---|---|---|---|---|---|---|
| `railmitra-pnr-status` | RailMitra | GET | `https://www.railmitra.com/pnr-status?pnr={pnr}` | none | html | [`railmitra.py`](../../endpoints/rail/pnr-status/railmitra.py) |
| `erail-seat-availability` | eRail.in | WS | `wss://signalr2.eall.in/hubs/scraping?role=requester&version=15&client={client}` | none | signalr-json | [`erail.mjs`](../../endpoints/rail/seat-availability/erail.mjs) |
