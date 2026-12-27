#!/usr/bin/env python3
"""Urban Dictionary define — Slang definitions from Urban Dictionary's undocumented JSON endpoint.

Unofficial endpoint: https://api.urbandictionary.com/v0/define?term={term}
No API key. Python 3.10+ stdlib only.

Usage:
    python3 urbandictionary.py <TERM> [--limit N] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://api.urbandictionary.com/v0/define"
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


def define(term: str, limit: int = 3) -> dict:
    """Return definitions for a term."""
    data = _request_json(API_URL, {"term": term})
    results = []
    for item in (data.get("list") or [])[: max(1, int(limit))]:
        results.append({
            "word": item.get("word"),
            "definition": item.get("definition"),
            "example": item.get("example"),
            "thumbs_up": item.get("thumbs_up"),
            "thumbs_down": item.get("thumbs_down"),
            "permalink": item.get("permalink"),
        })
    return {"results": results}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Urban Dictionary define")
    parser.add_argument("term", help="word or phrase")
    parser.add_argument("--limit", type=int, default=3, help="max definitions")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = define(args.term, args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for item in data.get("results") or []:
        text = str(item.get("definition", "")).replace("\r", " ").replace("\n", " ")
        print(f"{item.get('word', '?')}: {text[:180]}  [+{item.get('thumbs_up', 0)}/-{item.get('thumbs_down', 0)}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
