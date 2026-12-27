#!/usr/bin/env python3
"""Refresh the no-auth REST/JSON API catalog from public-apis (stdlib only)."""
from __future__ import annotations

import csv
import json
import re
import sys
import urllib.request
from pathlib import Path

SOURCE = "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md"
REPO = "https://github.com/public-apis/public-apis"
HERE = Path(__file__).resolve().parent


def parse_rows(markdown: str) -> list[dict]:
    category = ""
    rows: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for line in markdown.splitlines():
        heading = re.match(r"^### (.+)$", line)
        if heading:
            category = heading.group(1).strip()
            continue
        if not line.startswith("| ["):
            continue
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(parts) < 5:
            continue
        auth = parts[2].strip("`")
        https = parts[3].strip("`")
        if auth != "No" or https != "Yes":
            continue
        name = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", parts[0]).strip()
        link = re.search(r"\((https?://[^)]+)\)", parts[0])
        url = link.group(1) if link else ""
        description = re.sub(r"\s+", " ", parts[1]).strip()
        cors = parts[4].strip("`")
        key = (name.lower(), url)
        if key in seen:
            continue
        seen.add(key)
        rows.append(
            {
                "category": category,
                "name": name,
                "url": url,
                "description": description,
                "auth": "No",
                "https": "Yes",
                "cors": cors,
            }
        )
    rows.sort(key=lambda row: (row["category"].lower(), row["name"].lower(), row["url"]))
    return rows


def main() -> int:
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "smashsus-api-catalog/1.0"})
    with urllib.request.urlopen(req, timeout=45) as response:
        markdown = response.read().decode("utf-8", "replace")

    rows = parse_rows(markdown)
    if not rows:
        print("error: no rows parsed; upstream format may have changed", file=sys.stderr)
        return 1

    meta = {
        "source": REPO,
        "filter": "Auth=No and HTTPS=Yes",
        "count": len(rows),
        "apis": rows,
    }
    (HERE / "noauth-https.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    fields = ["category", "name", "url", "description", "auth", "https", "cors"]
    with (HERE / "noauth-https.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} entries to {HERE / 'noauth-https.json'} and .csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
