# Rick and Morty characters

Character search from the Rick and Morty API.

Source: [rickandmortyapi.com](https://rickandmortyapi.com/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 rickandmorty.py [NAME]
python3 rickandmorty.py [NAME] --json
```



## Library

```python
from rickandmorty import search_characters

data = search_characters("<NAME>")
```

## Output shape

```json
{
  "info": {"count": 0},
  "results": [{"name": "<NAME>", "species": "<SPECIES>", "status": "<STATUS>"}]
}
```
