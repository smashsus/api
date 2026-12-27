#!/usr/bin/env python3
"""ICD-10-CM search — Search ICD-10-CM diagnosis codes and names.

Source: https://clinicaltables.nlm.nih.gov/apidoc/icd10cm/v3/doc.html (no API key, stdlib only).

Usage:
    python3 clinicaltables.py <TERMS> [--limit N] [--json]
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

API_URL = "https://clinicaltables.nlm.nih.gov/api/icd10cm/v3/search"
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


def search_codes(terms: str, limit: int = 10) -> dict:
    """Search ICD-10-CM codes by term."""
    data = _get_json(API_URL, {"sf": "code,name", "terms": terms, "maxList": max(1, int(limit))})
    if not isinstance(data, list) or len(data) < 4:
        raise ApiError("unexpected response shape")
    pairs = data[3] or []
    return {"total": data[0], "results": [{"code": p[0], "name": p[1]} for p in pairs if isinstance(p, list) and len(p) >= 2]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="ICD-10-CM search")
    parser.add_argument("terms", help="search term")
    parser.add_argument("--limit", type=int, default=10, help="max results")
    parser.add_argument("--json", action="store_true", help="print raw JSON")
    args = parser.parse_args(argv)
    try:
        data = search_codes(args.terms, args.limit)
    except (ApiError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    print(f"{data.get('total', 0)} matches")
    for row in (data.get("results") or [])[: max(1, int(args.limit))]:
        print(f"{row.get('code', '')}  {row.get('name', '')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
