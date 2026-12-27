#!/usr/bin/env python3
"""CoinMarketCap data-api listing — Crypto listing from CoinMarketCap's internal `data-api` endpoint.

Unofficial endpoint: https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listing
No API key. Python 3.10+ stdlib only.

Usage:
    python3 coinmarketcap.py [--limit N] [--json]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

API_URL = "https://api.coinmarketcap.com/data-api/v3/cryptocurrency/listing"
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


def list_cryptos(limit: int = 10) -> dict:
    """Return the top cryptocurrencies by rank."""
    data = _request_json(API_URL, {"limit": max(1, int(limit))})
    items = (data.get("data") or {}).get("cryptoCurrencyList") or []
    return {"total": (data.get("data") or {}).get("totalCount", len(items)), "items": items}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CoinMarketCap data-api listing")
    parser.add_argument("--limit", type=int, default=10, help="number of coins")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = list_cryptos(args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    for coin in data.get("items") or []:
        quote = ((coin.get("quotes") or [{}])[0].get("price")) if coin.get("quotes") else None
        print(f"{coin.get('cmcRank', '?'):>3}  {coin.get('symbol', '?'):6} {coin.get('name', '?'):20} price={quote}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
