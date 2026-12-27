# Genderize gender prediction

Predicted gender from a first name.

Source: [genderize.io](https://genderize.io/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 genderize.py <NAME>
python3 genderize.py <NAME> --json
```



## Library

```python
from genderize import predict_gender

data = predict_gender("<NAME>")
```

## Output shape

```json
{"count": 0, "name": "<NAME>", "gender": "female", "probability": 0.0}
```
