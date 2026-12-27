# Pokémon lookup

Pokémon data by name or id.

Source: [pokeapi.co](https://pokeapi.co/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 pokeapi.py <NAME_OR_ID>
python3 pokeapi.py <NAME_OR_ID> --json
```



## Library

```python
from pokeapi import get_pokemon

data = get_pokemon("<NAME_OR_ID>")
```

## Output shape

```json
{
  "id": 0,
  "name": "<NAME>",
  "height": 0,
  "weight": 0,
  "types": [{"type": {"name": "<TYPE>"}}]
}
```
