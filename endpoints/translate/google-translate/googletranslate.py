#!/usr/bin/env python3
"""Google Translate (clients5) — Translation via Google's internal clients5 dictionary Chrome extension endpoint.

Unofficial endpoint: https://clients5.google.com/translate_a/t?client=dict-chrome-ex&sl=auto&tl={target}&q={text}
No API key. Python 3.10+ stdlib only.

Usage:
    python3 googletranslate.py <TEXT> [--target hi] [--source auto] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://clients5.google.com/translate_a/t"
USER_AGENT = (
    "Mozilla/5.0 (Linux; Android 10; Pixel 7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36"
)


class ApiError(RuntimeError):
    pass


def _request_json(url: str, params: dict | None = None, payload: dict | None = None, timeout: float = 25.0):
    if params:
        clean = {k: v for k, v in params.items() if v is not None}
        if clean:
            url = f"{url}?{urllib.parse.urlencode(clean)}"
    body = None
    headers = {"User-Agent": USER_AGENT, "Accept": "application/json, text/javascript, */*"}
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method="POST" if body else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            text = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise ApiError(f"HTTP {exc.code}: {detail[:300]}") from exc
    except urllib.error.URLError as exc:
        raise ApiError(f"request failed: {exc.reason}") from exc
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ApiError(f"invalid JSON response: {text[:200]}") from exc


def translate(text: str, target: str = "hi", source: str = "auto") -> dict:
    """Translate text and return translated string plus detected source language."""
    raw = _request_json(API_URL, {"client": "dict-chrome-ex", "sl": source, "tl": target, "q": text})
    if not isinstance(raw, list) or not raw:
        raise ApiError("unexpected response shape")
    first = raw[0]
    if isinstance(first, list):
        translated = first[0] if first else ""
        detected = first[1] if len(first) > 1 else source
    else:
        translated, detected = str(first), source
    return {"text": translated, "detected_source": detected, "target": target}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Google Translate (clients5)")
    parser.add_argument("text", help="text to translate")
    parser.add_argument("--target", default="hi", help="target language code")
    parser.add_argument("--source", default="auto", help="source language code or auto")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = translate(args.text, args.target, args.source)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"[{data.get('detected_source')} -> {data.get('target')}] {data.get('text')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
