# Nationalize nationality prediction

Predicted nationality distribution for a first name.

Source: [nationalize.io](https://nationalize.io/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 nationalize.py <NAME>
python3 nationalize.py <NAME> --json
```



## Library

```python
from nationalize import predict_nationality

data = predict_nationality("<NAME>")
```

## Output shape

```json
{"count": 0, "name": "<NAME>", "country": [{"country_id": "XX", "probability": 0.0}]}
```
