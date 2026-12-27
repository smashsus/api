#!/usr/bin/env python3
"""Wikipedia summary — Page summary and thumbnail from Wikipedia REST API.

Source: https://en.wikipedia.org/api/rest_v1/ (no API key, stdlib only).

Usage:
    python3 wikipedia.py <TITLE> [--json]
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

API_URL = "https://en.wikipedia.org/api/rest_v1/page/summary"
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


def get_summary(title: str) -> dict:
    """Return a Wikipedia page summary."""
    slug = urllib.parse.quote(str(title).strip().replace(" ", "_"), safe="")
    return _get_json(f"{API_URL}/{slug}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Wikipedia summary")
    parser.add_argument("title", help="page title")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_summary(args.title)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"{data.get('title', '?')}: {str(data.get('extract', ''))[:200]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
