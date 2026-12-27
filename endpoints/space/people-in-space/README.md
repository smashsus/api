# People in space

People currently in space and their craft.

Source: [api.open-notify.org](http://api.open-notify.org/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 opennotify.py
python3 opennotify.py --json
```



## Library

```python
from opennotify import get_people

data = get_people()
```

## Output shape

```json
{
  "number": 0,
  "people": [{"name": "<NAME>", "craft": "ISS"}]
}
```
