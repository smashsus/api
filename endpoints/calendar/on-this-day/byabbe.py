#!/usr/bin/env python3
"""On this day — Historical events for a month and day.

Source: https://byabbe.se/on-this-day/ (no API key, stdlib only).

Usage:
    python3 byabbe.py <MONTH> <DAY> [--json]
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

API_URL = "https://byabbe.se/on-this-day"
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


def get_events(month: int, day: int) -> dict:
    """Return historical events for a calendar date."""
    if not (1 <= int(month) <= 12 and 1 <= int(day) <= 31):
        raise ValueError("month must be 1-12 and day must be 1-31")
    return _get_json(f"{API_URL}/{int(month)}/{int(day)}/events.json")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="On this day")
    parser.add_argument("month", type=int, help="month 1-12")
    parser.add_argument("day", type=int, help="day 1-31")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_events(args.month, args.day)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for event in (data.get("events") or [])[:5]:
        print(f"{event.get('year', '?')}: {event.get('description', '')[:120]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
