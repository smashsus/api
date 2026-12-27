# seat-availability

Seat and Tatkal availability via eRail.in's SignalR hub
(`wss://signalr2.eall.in/hubs/scraping`, action `Seats`).
No keys, no packages — Node 22+ built-in `WebSocket`.

## CLI

```bash
node erail.mjs <train> <from> <to> <dd-Mon-yyyy> [class=3A] [quota=GN] [--json]
```

Example with placeholders:

```bash
node erail.mjs <TRAIN> <FROM> <TO> <DATE> 3A TQ     # Tatkal
node erail.mjs <TRAIN> <FROM> <TO> <DATE> 3A GN     # General
node erail.mjs <TRAIN> <FROM> <TO> <DATE> 3A TQ --json
```

- `class`: `1A 2A 3A CC FC SL 2S 3E`
- `quota`: `GN` General, `TQ` Tatkal, `PT` Premium Tatkal, `LD` Ladies, `SS` Lower Berth, `FT` Foreign, `HP` Handicapped, `YU` Youth, `DP` Duty Pass, `PH` Parliament

## Library

```js
import { checkAvailability, normalizeStatus } from './erail.mjs';

const res = await checkAvailability({
  train: '<TRAIN>', from: '<FROM>', to: '<TO>', date: '<DATE>', cls: '3A', quota: 'TQ',
});
// { train, from, to, date, class, quota, quotaName, status, available, kind, count, dates }
```

`normalizeStatus(text)` classifies eRail's strings into `{ status, available, kind, count }`:

| Raw | kind | available | count |
|---|---|---|---|
| `AVAILABLE 320` | `AVAILABLE` | true | 320 |
| `RAC 12` | `RAC` | true | 12 |
| `GNWL479/WL161` | `WL` | false | 479 |
| `REGRET/WL72` | `REGRET` | false | null |

`dates` lists the same train/class/quota across the upcoming run dates that eRail returns in the same response (keys are `d-m`, e.g. `2-1`).

Notes:
- eRail is a third-party site (not IRCTC); availability is for assistance only.
- The hub occasionally drops a connection; the CLI retries up to 3 times.
