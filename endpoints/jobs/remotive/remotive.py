#!/usr/bin/env python3
"""Remotive remote jobs — Remote job listings, optionally filtered by search.

Source: https://remotive.com/api/remote-jobs (no API key, stdlib only).

Usage:
    python3 remotive.py [--search QUERY] [--limit N] [--json]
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

API_URL = "https://remotive.com/api/remote-jobs"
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


def search_jobs(search: str = "", limit: int = 5) -> dict:
    """Return remote job listings."""
    params = {"limit": max(1, int(limit))}
    if search:
        params["search"] = search
    return _get_json(API_URL, params)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Remotive remote jobs")
    parser.add_argument("--search", default="", help="search terms")
    parser.add_argument("--limit", type=int, default=5, help="max jobs")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = search_jobs(args.search, args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for job in (data.get("jobs") or [])[: max(1, int(args.limit))]:
        print(f"{job.get('title', '?')} — {job.get('company_name', '?')} [{job.get('candidate_required_location', '')}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
