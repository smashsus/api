#!/usr/bin/env python3
"""Search the local archive/all-apis.json (stdlib only).

Examples:
    python3 query.py weather --limit 20
    python3 query.py --auth No --category Finance --limit 20
    python3 query.py --source APIs.guru --json
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "all-apis.json"


def main() -> int:
    parser = argparse.ArgumentParser(description="Search archive/all-apis.json")
    parser.add_argument("query", nargs="?", default="", help="substring matched on name, description, host, category")
    parser.add_argument("--auth", default="", help="auth value filter, e.g. No, apiKey, OAuth")
    parser.add_argument("--category", default="", help="category substring filter")
    parser.add_argument("--source", default="", help="source substring filter")
    parser.add_argument("--https", choices=["Yes", "No"], default="", help="HTTPS filter")
    parser.add_argument("--limit", type=int, default=30, help="max rows to print")
    parser.add_argument("--json", action="store_true", help="print raw JSON array")
    args = parser.parse_args()

    data = json.loads(ARCHIVE.read_text(encoding="utf-8"))
    needle = args.query.strip().lower()
    rows = []
    for row in data["apis"]:
        if args.auth and str(row.get("auth", "")).lower() != args.auth.lower():
            continue
        if args.https and str(row.get("https", "")) != args.https:
            continue
        if args.category and args.category.lower() not in str(row.get("category", "")).lower():
            continue
        if args.source and not any(args.source.lower() in s.lower() for s in row.get("sources") or []):
            continue
        haystack = " ".join(
            str(row.get(key, "")) for key in ("name", "title", "description", "host", "category", "endpoint")
        ).lower()
        if needle and needle not in haystack:
            continue
        rows.append(row)

    if args.json:
        print(json.dumps(rows[: max(1, args.limit)], indent=2, ensure_ascii=False))
        return 0

    print(f"{len(rows)} matches (showing {min(len(rows), max(1, args.limit))})")
    for row in rows[: max(1, args.limit)]:
        auth = row.get("auth") or "unknown"
        print(
            f"{row.get('host', ''):28} {str(row.get('name', ''))[:34]:34} "
            f"auth={str(auth)[:12]:12} {row.get('url', '')}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
