#!/usr/bin/env python3
"""Refresh the API catalog from several independent public sources (stdlib only).

Sources:
  - public-apis/public-apis          (auth + https annotations, README tables)
  - public-api-lists/public-api-lists (auth + https annotations, README tables)
  - n0shake/Public-APIs              (open/trial annotation, README tables)
  - APIs.guru openapi-directory      (OpenAPI specs metadata, JSON)
  - keyless-apis.json                (curated local snapshot, left untouched)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES_DIR = HERE / "sources"
UA = "smashsus-api-catalog/1.0 (+https://github.com/smashsus/api)"

PUBLIC_APIS = (
    "public-apis/public-apis",
    "https://raw.githubusercontent.com/public-apis/public-apis/master/README.md",
)
PUBLIC_API_LISTS = (
    "public-api-lists/public-api-lists",
    "https://raw.githubusercontent.com/public-api-lists/public-api-lists/master/README.md",
)
NOSHAKE = (
    "n0shake/Public-APIs",
    "https://raw.githubusercontent.com/n0shake/Public-APIs/master/README.md",
)
APIS_GURU = (
    "APIs.guru/openapi-directory",
    "https://api.apis.guru/v2/list.json",
)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as response:
        return response.read().decode("utf-8", "replace")


def _clean(cell: str) -> str:
    return re.sub(r"\s+", " ", cell.strip().strip("`").strip())


def _name_and_url(cell: str) -> tuple[str, str]:
    link = re.search(r"\((https?://[^)]+)\)", cell)
    name = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell).replace("*", "").strip()
    return _clean(name), (link.group(1) if link else "")


def _table_rows(markdown: str, auth_column: bool) -> list[dict]:
    """Parse markdown tables that look like API directory rows."""
    category = ""
    rows: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for line in markdown.splitlines():
        heading = re.match(r"^###\s+(.+)$", line)
        if heading:
            category = re.sub(r"\[.*?\]\(.*?\)", "", heading.group(1)).strip()
            continue
        if not line.startswith("| ["):
            continue
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        if len(parts) < 3:
            continue
        name, url = _name_and_url(parts[0])
        if not url or not name:
            continue
        key = (name.lower(), url)
        if key in seen:
            continue
        seen.add(key)
        description = _clean(parts[1]) if len(parts) > 1 else ""
        if auth_column:
            if len(parts) < 5:
                continue
            row = {
                "category": category,
                "name": name,
                "url": url,
                "description": description,
                "auth": _clean(parts[2]),
                "https": _clean(parts[3]),
                "cors": _clean(parts[4]),
            }
        else:
            access = _clean(parts[2]) if len(parts) > 2 else ""
            if "Open Source" in access:
                access = "open-source"
            elif "💸" in access:
                access = "paid"
            elif access in ("N/A", "Unknown", ""):
                access = "unknown"
            row = {
                "category": category,
                "name": name,
                "url": url,
                "description": description,
                "access": access,
            }
        rows.append(row)
    rows.sort(key=lambda row: (row["category"].lower(), row["name"].lower(), row["url"]))
    return rows


def parse_public_apis(markdown: str) -> list[dict]:
    rows = _table_rows(markdown, auth_column=True)
    return [row for row in rows if row["auth"].lower() == "no" and row["https"] == "Yes"]


def parse_public_api_lists(markdown: str) -> list[dict]:
    return _table_rows(markdown, auth_column=True)


def parse_noshake(markdown: str) -> list[dict]:
    return _table_rows(markdown, auth_column=False)


def parse_apis_guru(raw: str) -> list[dict]:
    data = json.loads(raw)
    rows: list[dict] = []
    for name, entry in data.items():
        preferred = entry.get("preferred")
        version = entry.get("versions", {}).get(preferred, {})
        info = version.get("info", {})
        rows.append(
            {
                "name": name,
                "title": info.get("title") or name,
                "description": info.get("description") or "",
                "categories": info.get("x-apisguru-categories") or [],
                "provider": info.get("x-providerName") or "",
                "version": preferred,
                "swagger_url": version.get("swaggerUrl") or "",
                "openapi": version.get("openapiVer") or "",
                "spec_page": version.get("link") or "",
                "updated": version.get("updated") or "",
            }
        )
    rows.sort(key=lambda row: row["name"].lower())
    return rows


def _host(url: str) -> str:
    match = re.match(r"https?://([^/]+)", url or "")
    return match.group(1).lower().removeprefix("www.") if match else ""


def write_json(path: Path, payload) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_csv(path: Path, fields: list[str], rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)

    public_apis = parse_public_apis(fetch(PUBLIC_APIS[1]))
    public_api_lists_all = parse_public_api_lists(fetch(PUBLIC_API_LISTS[1]))
    noshake = parse_noshake(fetch(NOSHAKE[1]))
    apis_guru = parse_apis_guru(fetch(APIS_GURU[1]))
    if not (public_apis and public_api_lists_all and noshake and apis_guru):
        print("error: one or more sources parsed empty; upstream format may have changed", file=sys.stderr)
        return 1

    public_api_lists_noauth = [
        row
        for row in public_api_lists_all
        if row["auth"].lower() == "no" and row["https"] == "Yes"
    ]

    # Merge no-auth / HTTPS rows, keeping every source that lists an API.
    merged: dict[tuple[str, str], dict] = {}
    for source, rows in (
        (PUBLIC_APIS[0], public_apis),
        (PUBLIC_API_LISTS[0], public_api_lists_noauth),
    ):
        for row in rows:
            key = (_host(row["url"]), row["name"].lower())
            if key in merged:
                existing = merged[key]
                if source not in existing["sources"]:
                    existing["sources"].append(source)
                existing["sources"].sort()
                continue
            merged[key] = {
                "category": row["category"],
                "name": row["name"],
                "url": row["url"],
                "description": row["description"],
                "auth": "No",
                "https": "Yes",
                "cors": row.get("cors", ""),
                "sources": [source],
            }
    merged_rows = sorted(
        merged.values(), key=lambda row: (row["category"].lower(), row["name"].lower(), row["url"])
    )

    write_json(
        SOURCES_DIR / "public-apis.json",
        {"source": PUBLIC_APIS[0], "url": PUBLIC_APIS[1], "filter": "Auth=No and HTTPS=Yes", "count": len(public_apis), "apis": public_apis},
    )
    write_json(
        SOURCES_DIR / "public-api-lists.json",
        {"source": PUBLIC_API_LISTS[0], "url": PUBLIC_API_LISTS[1], "count": len(public_api_lists_all), "apis": public_api_lists_all},
    )
    write_json(
        SOURCES_DIR / "n0shake-public-apis.json",
        {"source": NOSHAKE[0], "url": NOSHAKE[1], "note": "access is open-source/paid/unknown, not an auth guarantee", "count": len(noshake), "apis": noshake},
    )
    write_json(
        SOURCES_DIR / "apisguru-openapi.json",
        {"source": APIS_GURU[0], "url": APIS_GURU[1], "note": "OpenAPI spec metadata for all listed APIs regardless of auth", "count": len(apis_guru), "apis": apis_guru},
    )

    write_json(
        HERE / "noauth-https.json",
        {
            "description": "Merged index of public REST/JSON APIs advertised as no-auth and HTTPS",
            "sources": [PUBLIC_APIS[0], PUBLIC_API_LISTS[0]],
            "count": len(merged_rows),
            "apis": merged_rows,
        },
    )
    fields = ["category", "name", "url", "description", "auth", "https", "cors", "sources"]
    csv_rows = [{**row, "sources": ";".join(row["sources"])} for row in merged_rows]
    write_csv(HERE / "noauth-https.csv", fields, csv_rows)

    print(
        f"public-apis={len(public_apis)} public-api-lists={len(public_api_lists_all)} "
        f"(noauth+https={len(public_api_lists_noauth)}) n0shake={len(noshake)} "
        f"apisguru={len(apis_guru)} merged-noauth={len(merged_rows)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
