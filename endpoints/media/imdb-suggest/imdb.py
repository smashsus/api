#!/usr/bin/env python3
"""IMDb suggestion search — Autocomplete/search suggestions from IMDb's internal suggestion host.

Unofficial endpoint: https://v3.sg.media-imdb.com/suggestion/x/{query}.json
No API key. Python 3.10+ stdlib only.

Usage:
    python3 imdb.py <QUERY> [--limit N] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://v3.sg.media-imdb.com/suggestion/x"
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


def search_titles(query: str, limit: int = 5) -> dict:
    """Search IMDb titles, people and companies."""
    slug = urllib.parse.quote(str(query).strip().lower().replace(" ", "_"), safe="")
    data = _request_json(f"{API_URL}/{slug}.json")
    results = []
    for item in (data.get("d") or [])[: max(1, int(limit))]:
        results.append({
            "id": item.get("id"),
            "title": item.get("l"),
            "type": item.get("qid") or item.get("q"),
            "year": item.get("y"),
            "stars": item.get("s"),
            "image": (item.get("i") or {}).get("imageUrl"),
        })
    return {"results": results}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="IMDb suggestion search")
    parser.add_argument("query", help="title, person or company")
    parser.add_argument("--limit", type=int, default=5, help="max results")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = search_titles(args.query, args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for item in data.get("results") or []:
        print(f"{item.get('id', ''):12} {item.get('title', '?')} ({item.get('year', '?')})  [{item.get('type', '')}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
