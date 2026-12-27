# Agify age prediction

Predicted age from a first name.

Source: [agify.io](https://agify.io/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 agify.py <NAME>
python3 agify.py <NAME> --json
```



## Library

```python
from agify import predict_age

data = predict_age("<NAME>")
```

## Output shape

```json
{"count": 0, "name": "<NAME>", "age": 0}
```
