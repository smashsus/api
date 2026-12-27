#!/usr/bin/env python3
"""Hacker News top stories — Top story ids resolved to titles, scores and links.

Source: https://github.com/HackerNews/API (no API key, stdlib only).

Usage:
    python3 hackernews.py [--limit N] [--json]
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

API_URL = "https://hacker-news.firebaseio.com/v0"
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


def get_top_stories(limit: int = 5) -> dict:
    """Return the current top stories."""
    ids = _get_json(f"{API_URL}/topstories.json") or []
    stories = []
    for item_id in ids[: max(1, int(limit))]:
        item = _get_json(f"{API_URL}/item/{item_id}.json")
        if isinstance(item, dict):
            stories.append({key: item.get(key) for key in ("id", "title", "by", "score", "url", "time")})
    return {"stories": stories}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Hacker News top stories")
    parser.add_argument("--limit", type=int, default=5, help="number of stories")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_top_stories(args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for story in data.get("stories") or []:
        print(f"{story.get('score', 0):>4}  {story.get('title', '')}  {story.get('url') or ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
