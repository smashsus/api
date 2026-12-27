#!/usr/bin/env python3
"""USGS earthquakes — Recent earthquakes from a USGS summary feed.

Source: https://earthquake.usgs.gov/earthquakes/feed/v1.0/geojson.php (no API key, stdlib only).

Usage:
    python3 usgs.py [--feed FEED] [--json]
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

API_URL = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary"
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


def get_feed(feed: str = "4.5_day") -> dict:
    """Return a USGS summary feed as GeoJSON."""
    if not re.fullmatch(r"(all|1\.0|2\.5|4\.5|significant)_(hour|day|week|month)", feed):
        raise ValueError("feed must be like all_day, 4.5_week, significant_month")
    return _get_json(f"{API_URL}/{feed}.geojson")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="USGS earthquakes")
    parser.add_argument("--feed", default="4.5_day", help="summary feed, e.g. 4.5_day or all_week")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_feed(args.feed)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    features = data.get("features") or []
    print(f"{len(features)} events ({args.feed})")
    for feature in features[:5]:
        props = feature.get("properties") or {}
        print(f"  M{props.get('mag')}  {props.get('place')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
