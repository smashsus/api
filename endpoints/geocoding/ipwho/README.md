# IP geolocation

Geolocation and network details for an IP address.

Source: [ipwho.is](https://ipwho.is/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 ipwho.py [IP]
python3 ipwho.py [IP] --json
```



## Library

```python
from ipwho import lookup_ip

data = lookup_ip("<IP>")
```

## Output shape

```json
{
  "ip": "<IP>",
  "success": true,
  "city": "Example",
  "region": "Example",
  "country": "Example"
}
```
