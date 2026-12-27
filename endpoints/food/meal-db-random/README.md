# Random meal

Random recipe from TheMealDB.

Source: [themealdb.com](https://www.themealdb.com/api.php) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 themealdb.py
python3 themealdb.py --json
```



## Library

```python
from themealdb import get_random_meal

data = get_random_meal()
```

## Output shape

```json
{
  "meals": [{"idMeal": "00000", "strMeal": "<MEAL>", "strCategory": "<CATEGORY>", "strArea": "<AREA>"}]
}
```
