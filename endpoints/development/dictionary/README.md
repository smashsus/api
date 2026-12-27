# Dictionary lookup

Definitions and phonetics for an English word.

Source: [dictionaryapi.dev](https://dictionaryapi.dev/) — no API key, Python 3.10+ stdlib only.

## CLI

```bash
python3 dictionaryapi.py <WORD>
python3 dictionaryapi.py <WORD> --json
```



## Library

```python
from dictionaryapi import lookup_word

data = lookup_word("<WORD>")
```

## Output shape

```json
[
  {"word": "<WORD>", "phonetic": "...", "meanings": [{"partOfSpeech": "...", "definitions": [{"definition": "..."}]}]}
]
```
