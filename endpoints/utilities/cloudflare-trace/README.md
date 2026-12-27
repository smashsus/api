# Cloudflare trace

Connection trace returned by Cloudflare's internal `cdn-cgi/trace` handler. Plain-text `key=value` lines, unofficial, no key.

- Source: https://www.cloudflare.com/cdn-cgi/trace
- Verified: 2026-12-27

## CLI

```bash
python3 cftrace.py
python3 cftrace.py --json
```

## Library

```python
from cftrace import get_trace

data = get_trace()
```

## Output shape

```json
{
  "fl": "...",
  "h": "www.cloudflare.com",
  "ip": "<IP>",
  "ts": "0",
  "visit_scheme": "https",
  "uag": "...",
  "colo": "BOM",
  "sliver": "none",
  "http": "http/2",
  "loc": "IN",
  "tls": "TLSv1.3",
  "sni": "off"
}
```
