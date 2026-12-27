# api

Small, dependency-free clients for public web endpoints, grouped by purpose.

## Layout

```
endpoints/
└── rail/
    ├── README.md
    ├── pnr-status/
    │   ├── railmitra.py    # PNR status via RailMitra
    │   └── README.md
    └── seat-availability/
        ├── erail.mjs       # seat / Tatkal availability via eRail SignalR
        └── README.md
```

## Rules

- No API keys. Python 3.10+ and Node 22+ (built-in `WebSocket` / `fetch`), stdlib only.
- **No real data in the repo**: no real PNRs, phone numbers, names, tickets or journey details in code, docs, fixtures or commits. Examples use placeholders only.
- One endpoint per directory: a client, a short README (source, inputs, output), no cross-directory coupling.
