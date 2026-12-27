#!/usr/bin/env python3
"""IP geolocation — Geolocation and network details for an IP address.

Source: https://ipwho.is/ (no API key, stdlib only).

Usage:
    python3 ipwho.py [IP] [--json]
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

API_URL = "https://ipwho.is"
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


def lookup_ip(ip: str = "") -> dict:
    """Return geolocation data for an IP (caller IP when empty)."""
    url = f"{API_URL}/{urllib.parse.quote(ip.strip())}" if ip.strip() else API_URL + "/"
    data = _get_json(url)
    if isinstance(data, dict) and data.get("success") is False:
        raise ApiError(str(data.get("message") or "lookup failed"))
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="IP geolocation")
    parser.add_argument("ip", nargs="?", default="", help="IP address (omit for caller IP)")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = lookup_ip(args.ip)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"{data.get('ip', '')}  {data.get('city', '')}, {data.get('region', '')}, {data.get('country', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
