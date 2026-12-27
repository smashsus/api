#!/usr/bin/env python3
"""APIs.guru directory search — Search the APIs.guru OpenAPI directory by name or description.

Source: https://api.apis.guru/v2/list.json (no API key, stdlib only).

Usage:
    python3 apisguru.py [QUERY] [--limit N] [--json]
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

API_URL = "https://api.apis.guru/v2/list.json"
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


def search_apis(query: str = "", limit: int = 10) -> dict:
    """List or search APIs in the APIs.guru directory."""
    catalog = _get_json(API_URL)
    needle = query.strip().lower()
    hits = []
    for name, entry in catalog.items():
        preferred = entry.get("preferred")
        version = (entry.get("versions") or {}).get(preferred, {})
        info = version.get("info") or {}
        haystack = f"{name} {info.get('title', '')} {info.get('description', '')}".lower()
        if needle and needle not in haystack:
            continue
        hits.append({
            "name": name,
            "title": info.get("title") or name,
            "description": info.get("description") or "",
            "version": preferred,
            "swagger_url": version.get("swaggerUrl") or "",
            "spec_page": version.get("link") or "",
        })
    hits.sort(key=lambda item: item["name"].lower())
    return {"total": len(hits), "apis": hits[: max(1, int(limit))]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="APIs.guru directory search")
    parser.add_argument("query", nargs="?", default="", help="search terms (omit to list)")
    parser.add_argument("--limit", type=int, default=10, help="max results")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = search_apis(args.query, args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"{data.get('total', 0)} matching APIs")
    for api in data.get("apis") or []:
        print(f"{api.get('name', '?')}  —  {api.get('title', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
