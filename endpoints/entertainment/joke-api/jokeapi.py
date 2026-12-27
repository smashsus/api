#!/usr/bin/env python3
"""JokeAPI — Random joke from a category.

Source: https://jokeapi.dev/ (no API key, stdlib only).

Usage:
    python3 jokeapi.py [--category CATEGORY] [--json]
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

API_URL = "https://v2.jokeapi.dev/joke"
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


def get_joke(category: str = "Any") -> dict:
    """Return a single-part joke from a category."""
    if not re.fullmatch(r"[A-Za-z]+", category):
        raise ValueError("category must be one word such as Any, Programming, Pun")
    data = _get_json(f"{API_URL}/{category}", {"type": "single"})
    if isinstance(data, dict) and data.get("error"):
        raise ApiError(str(data.get("message") or "joke lookup failed"))
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="JokeAPI")
    parser.add_argument("--category", default="Any", help="joke category")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_joke(args.category)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(data.get("joke", ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
