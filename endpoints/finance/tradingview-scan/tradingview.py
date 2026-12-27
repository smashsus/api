#!/usr/bin/env python3
"""TradingView scanner — Quote and scan one symbol from TradingView's internal scanner endpoint.

Unofficial endpoint: https://scanner.tradingview.com/{market}/scan (POST, used by the TradingView screener)
No API key. Python 3.10+ stdlib only.

Usage:
    python3 tradingview.py <SYMBOL> [--exchange NSE] [--market india] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://scanner.tradingview.com"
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


def scan_symbol(symbol: str, exchange: str = "NSE", market: str = "india", columns: list[str] | None = None) -> dict:
    """Scan a single ticker and return its requested columns."""
    ticker = f"{exchange.upper()}:{symbol.upper()}"
    cols = columns or ["close", "change", "volume", "market_cap_basic"]
    payload = {"symbols": {"tickers": [ticker]}, "columns": cols}
    data = _request_json(f"{API_URL}/{market.lower()}/scan", payload=payload)
    rows = []
    for item in data.get("data") or []:
        values = item.get("d") or []
        rows.append({"symbol": item.get("s", ticker), **{cols[i]: values[i] for i in range(min(len(cols), len(values)))}})
    return {"total": data.get("totalCount", len(rows)), "results": rows}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="TradingView scanner")
    parser.add_argument("symbol", help="ticker symbol, e.g. INFY")
    parser.add_argument("--exchange", default="NSE", help="exchange prefix, e.g. NSE, NASDAQ")
    parser.add_argument("--market", default="india", help="scanner market, e.g. india, america")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = scan_symbol(args.symbol, args.exchange, args.market)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for row in data.get("results") or []:
        print(f"{row.get('symbol')}  close={row.get('close')}  change={row.get('change')}  volume={row.get('volume')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
