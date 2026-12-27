#!/usr/bin/env python3
"""Sunrise and sunset — Sunrise, sunset, solar noon and day length for a coordinate.

Source: https://sunrise-sunset.org/api (no API key, stdlib only).

Usage:
    python3 sunrisesunset.py <LAT> <LON> [--json]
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

API_URL = "https://api.sunrise-sunset.org/json"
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


def get_sun_times(lat: float, lon: float) -> dict:
    """Return sunrise/sunset data for a latitude/longitude."""
    return _get_json(API_URL, {"lat": lat, "lng": lon, "formatted": 0})


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sunrise and sunset")
    parser.add_argument("lat", type=float, help="latitude")
    parser.add_argument("lon", type=float, help="longitude")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_sun_times(args.lat, args.lon)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    res = data.get("results") or {}
    print(f"sunrise {res.get('sunrise')}  sunset {res.get('sunset')}  day {res.get('day_length')}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
