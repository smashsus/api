#!/usr/bin/env python3
"""Cloudflare trace — plain-text connection trace from cloudflare.com/cdn-cgi/trace.

Unofficial endpoint: https://www.cloudflare.com/cdn-cgi/trace
No API key. Python 3.10+ stdlib only.

Usage:
    python3 cftrace.py [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request

API_URL = "https://www.cloudflare.com/cdn-cgi/trace"
USER_AGENT = (
    "Mozilla/5.0 (Linux; Android 10; Pixel 7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36"
)


class ApiError(RuntimeError):
    pass


def get_trace() -> dict:
    """Return the Cloudflare trace as a key/value dict."""
    req = urllib.request.Request(API_URL, headers={"User-Agent": USER_AGENT, "Accept": "text/plain"})
    try:
        with urllib.request.urlopen(req, timeout=20) as response:
            text = response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise ApiError(f"HTTP {exc.code}: {detail[:300]}") from exc
    except urllib.error.URLError as exc:
        raise ApiError(f"request failed: {exc.reason}") from exc
    trace = {}
    for line in text.splitlines():
        if "=" in line:
            key, value = line.split("=", 1)
            trace[key.strip()] = value.strip()
    if not trace:
        raise ApiError(f"unexpected trace response: {text[:200]}")
    return trace


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cloudflare trace")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_trace()
    except ApiError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"ip={data.get('ip')}  loc={data.get('loc')}  colo={data.get('colo')}  http={data.get('http')}  tls={data.get('tls')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
