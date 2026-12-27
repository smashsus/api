#!/usr/bin/env python3
"""HTTP Dog — Dog image metadata for an HTTP status code.

Source: https://http.dog/ (no API key, stdlib only).

Usage:
    python3 httpdog.py [STATUS_CODE] [--json]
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

API_URL = "https://http.dog"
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


def get_status_dog(status_code: int = 404) -> dict:
    """Return the HTTP Dog record for a status code."""
    code = int(status_code)
    if not 100 <= code <= 599:
        raise ValueError("status_code must be between 100 and 599")
    return _get_json(f"{API_URL}/{code}.json")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HTTP Dog")
    parser.add_argument("status_code", nargs="?", type=int, default=404, help="HTTP status code")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_status_dog(args.status_code)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"{data.get('status_code')} {data.get('title', '')} — {data.get('url', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
