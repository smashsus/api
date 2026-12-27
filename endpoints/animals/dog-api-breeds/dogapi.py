#!/usr/bin/env python3
"""Dog API breeds — Dog breed list from dogapi.dog.

Source: https://dogapi.dog/docs/api-v2 (no API key, stdlib only).

Usage:
    python3 dogapi.py [--limit N] [--json]
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://dogapi.dog/api/v2/breeds"
USER_AGENT = "smashsus-api/1.0 (+https://github.com/smashsus/api)"


class ApiError(RuntimeError):
    pass


def _get_json(url: str, params: dict | None = None, timeout: float = 25.0):
    if params:
        clean = {k: v for k, v in params.items() if v is not None}
        if clean:
            url = f"{url}?{urllib.parse.urlencode(clean)}"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/json, text/javascript, */*"},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as response:
            body = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise ApiError(f"HTTP {exc.code}: {detail[:300]}") from exc
    except urllib.error.URLError as exc:
        raise ApiError(f"request failed: {exc.reason}") from exc
    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise ApiError(f"invalid JSON response: {body[:200]}") from exc


def list_breeds(limit: int = 5) -> dict:
    """Return a page of dog breeds."""
    return _get_json(API_URL, {"page[size]": max(1, int(limit))})


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dog API breeds")
    parser.add_argument("--limit", type=int, default=5, help="max breeds")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = list_breeds(args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for item in (data.get("data") or [])[: max(1, int(args.limit))]:
        attrs = item.get("attributes") or {}
        print(f"{attrs.get('name', '?')}  [{item.get('id', '')}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
