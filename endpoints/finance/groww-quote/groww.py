#!/usr/bin/env python3
"""Groww live price — Live stock quote from Groww's internal `tr_live_prices` endpoint.

Unofficial endpoint: https://groww.in/v1/api/stocks_data/v1/tr_live_prices/exchange/{exchange}/segment/{segment}/{symbol}/latest
No API key. Python 3.10+ stdlib only.

Usage:
    python3 groww.py <SYMBOL> [--exchange NSE] [--segment CASH] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://groww.in/v1/api/stocks_data/v1/tr_live_prices/exchange"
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


def get_live_price(symbol: str, exchange: str = "NSE", segment: str = "CASH") -> dict:
    """Return Groww's live quote object for a stock symbol."""
    url = f"{API_URL}/{urllib.parse.quote(exchange.upper())}/segment/{urllib.parse.quote(segment.upper())}/{urllib.parse.quote(symbol.upper())}/latest"
    return _request_json(url)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Groww live price")
    parser.add_argument("symbol", help="stock symbol, e.g. INFY")
    parser.add_argument("--exchange", default="NSE", help="exchange, e.g. NSE or BSE")
    parser.add_argument("--segment", default="CASH", help="segment, e.g. CASH, FNO")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = get_live_price(args.symbol, args.exchange, args.segment)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"{data.get('symbol', '')}  ltp={data.get('ltp')}  close={data.get('close')}  dayChange={data.get('dayChange')} ({data.get('dayChangePerc')}%)  high={data.get('high')}  low={data.get('low')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
