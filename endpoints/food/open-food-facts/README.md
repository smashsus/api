# Open Food Facts product

Product data by barcode.

Source: [openfoodfacts.org](https://world.openfoodfacts.org/data) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 openfoodfacts.py <BARCODE>
python3 openfoodfacts.py <BARCODE> --json
```



## Library

```python
from openfoodfacts import get_product

data = get_product("<BARCODE>")
```

## Output shape

```json
{
  "status": 1,
  "product": {"product_name": "<NAME>", "brands": "<BRAND>"}
}
```
