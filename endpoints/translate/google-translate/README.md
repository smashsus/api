# Google Translate (clients5)

Translation via Google's internal clients5 dictionary Chrome extension endpoint. Unofficial endpoint — not a documented public API.

- Source: https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl={target}&q={text}
- Auth: none
- Format: JSON
- Verified: 2026-12-27

## CLI

```bash
python3 googletranslate.py "hello world" --target hi
python3 googletranslate.py "hello world" --target hi --json
```

The classic translate.googleapis.com gtx route may return 429 from datacenter/shared IPs; clients5 is the fallback used here.

## Library

```python
from googletranslate import translate

data = translate("hello world", target="hi")
```

## Output shape

```json
{
  "text": "...",
  "detected_source": "en",
  "target": "hi"
}
```
