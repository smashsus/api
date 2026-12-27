#!/usr/bin/env python3
"""Stack Exchange search — Question search across Stack Exchange sites.

Source: https://api.stackexchange.com/docs (no API key, stdlib only).

Usage:
    python3 stackexchange.py <QUERY> [--site SITE] [--limit N] [--json]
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

API_URL = "https://api.stackexchange.com/2.3/search/advanced"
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


def search_questions(query: str, site: str = "stackoverflow", limit: int = 5) -> dict:
    """Search questions on a Stack Exchange site."""
    params = {"order": "desc", "sort": "relevance", "q": query, "site": site, "pagesize": max(1, int(limit))}
    return _get_json(API_URL, params)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stack Exchange search")
    parser.add_argument("query", help="search terms")
    parser.add_argument("--site", default="stackoverflow", help="Stack Exchange site")
    parser.add_argument("--limit", type=int, default=5, help="max results")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = search_questions(args.query, args.site, args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for item in (data.get("items") or [])[: max(1, int(args.limit))]:
        print(f"{item.get('title', '?')}  [{item.get('score', 0)}]  {item.get('link', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
