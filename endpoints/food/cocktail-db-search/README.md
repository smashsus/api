# Cocktail search

Search drinks by name.

Source: [thecocktaildb.com](https://www.thecocktaildb.com/api.php) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 thecocktaildb.py <NAME>
python3 thecocktaildb.py <NAME> --json
```



## Library

```python
from thecocktaildb import search_cocktails

data = search_cocktails("<NAME>")
```

## Output shape

```json
{
  "drinks": [{"idDrink": "00000", "strDrink": "<DRINK>"}]
}
```
