# Postal code lookup

Places for a country code and postal code.

Source: [zippopotam.us](https://api.zippopotam.us/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 zippopotam.py <COUNTRY_CODE> <POSTCODE>
python3 zippopotam.py <COUNTRY_CODE> <POSTCODE> --json
```



## Library

```python
from zippopotam import lookup_postcode

data = lookup_postcode("<COUNTRY_CODE>", "<POSTCODE>")
```

## Output shape

```json
{
  "country": "United States",
  "post code": "00000",
  "places": [{"place name": "Example", "state": "Example"}]
}
```
