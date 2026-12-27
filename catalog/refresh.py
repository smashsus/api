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
import datetime
import json
import re
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES_DIR = HERE / "sources"
ARCHIVE_DIR = HERE.parent / "archive"
ARCHIVE_SOURCES_DIR = ARCHIVE_DIR / "by-source"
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
            auth = _clean(parts[2])
            https = _clean(parts[3])
            if auth not in {"No", "apiKey", "OAuth", "X-Mashape-Key", "User-Agent"}:
                continue
            if https not in {"Yes", "No"}:
                continue
            row = {
                "category": category,
                "name": name,
                "url": url,
                "description": description,
                "auth": auth,
                "https": https,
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


def _md_cell(value, limit: int = 220) -> str:
    text = re.sub(r"\s+", " ", str(value or "")).replace("|", "\\|").strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _source_markdown(title: str, url: str, rows: list[dict], kind: str) -> str:
    lines = [f"# {title}", "", f"Source: {url}", "", f"{len(rows)} entries.", ""]
    if kind == "table":
        lines += [
            "| API | Category | Auth | HTTPS | Description |",
            "|---|---|---|---|---|",
        ]
        for row in rows:
            lines.append(
                f"| [{_md_cell(row.get('name'))}]({row.get('url', '')}) | {_md_cell(row.get('category'), 60)} "
                f"| {_md_cell(row.get('auth'), 20)} | {_md_cell(row.get('https'), 10)} | {_md_cell(row.get('description'))} |"
            )
    elif kind == "access":
        lines += ["| API | Category | Access | Description |", "|---|---|---|---|"]
        for row in rows:
            lines.append(
                f"| [{_md_cell(row.get('name'))}]({row.get('url', '')}) | {_md_cell(row.get('category'), 60)} "
                f"| {_md_cell(row.get('access'), 20)} | {_md_cell(row.get('description'))} |"
            )
    elif kind == "openapi":
        lines += ["| Spec | Title | Categories | Version | Spec URL |", "|---|---|---|---|---|"]
        for row in rows:
            lines.append(
                f"| {_md_cell(row.get('name'))} | {_md_cell(row.get('title'))} "
                f"| {_md_cell(', '.join(row.get('categories') or []), 60)} | {_md_cell(row.get('version'), 20)} "
                f"| {row.get('swagger_url', '')} |"
            )
    elif kind == "keyless":
        lines += ["| Name | Category | Endpoint | Example | Notes |", "|---|---|---|---|---|"]
        for row in rows:
            lines.append(
                f"| {_md_cell(row.get('name'))} | {_md_cell(row.get('category'), 40)} "
                f"| {_md_cell(row.get('endpoint'), 120)} | {_md_cell(row.get('example_model_or_tool'), 80)} "
                f"| {_md_cell(row.get('limits_and_notes'))} |"
            )
    lines.append("")
    return "\n".join(lines)


def build_archive(public_apis_all, public_api_lists_all, noshake, apis_guru, keyless_rows) -> dict:
    ARCHIVE_DIR.mkdir(parents=True, exist_ok=True)
    ARCHIVE_SOURCES_DIR.mkdir(parents=True, exist_ok=True)

    merged: dict[tuple[str, str, str], dict] = {}

    def add(entry: dict) -> None:
        host = entry.get("host") or _host(entry.get("url", ""))
        key = (host, str(entry.get("name", "")).lower(), str(entry.get("endpoint", "")).lower())
        if key in merged:
            existing = merged[key]
            for source in entry["sources"]:
                if source not in existing["sources"]:
                    existing["sources"].append(source)
                    existing["sources"].sort()
            for field, value in entry.items():
                if field != "sources" and value and not existing.get(field):
                    existing[field] = value
            return
        entry["host"] = host
        merged[key] = entry

    for source, rows in ((PUBLIC_APIS[0], public_apis_all), (PUBLIC_API_LISTS[0], public_api_lists_all)):
        for row in rows:
            add({**row, "sources": [source]})
    for row in noshake:
        add({**row, "sources": [NOSHAKE[0]], "auth": "", "https": "Yes" if row["url"].startswith("https://") else "No"})
    for row in apis_guru:
        provider = str(row.get("provider") or "")
        add(
            {
                "category": ", ".join(row.get("categories") or []),
                "name": row.get("name", ""),
                "title": row.get("title", ""),
                "url": f"https://{provider}" if provider and "://" not in provider else provider,
                "host": provider.lower().removeprefix("www."),
                "description": row.get("description", ""),
                "auth": "",
                "https": "Yes",
                "cors": "",
                "version": row.get("version", ""),
                "swagger_url": row.get("swagger_url", ""),
                "spec_page": row.get("spec_page", ""),
                "openapi": row.get("openapi", ""),
                "sources": [APIS_GURU[0]],
            }
        )
    for row in keyless_rows:
        url = str(row.get("base_url") or "").split(" ; ")[0].strip()
        add(
            {
                "category": row.get("category", ""),
                "name": row.get("name", ""),
                "url": url,
                "endpoint": row.get("endpoint", ""),
                "description": row.get("limits_and_notes", ""),
                "auth": row.get("auth_or_key", ""),
                "https": "Yes" if url.startswith("https://") else "No",
                "cors": "",
                "example": row.get("example_model_or_tool", ""),
                "status": row.get("status", ""),
                "verified": row.get("verified_date", ""),
                "source_language": row.get("source_language", ""),
                "source_url": row.get("source_url", ""),
                "sources": ["keyless-apis (local snapshot)"],
            }
        )

    all_rows = sorted(merged.values(), key=lambda row: (str(row.get("host", "")), str(row.get("name", "")).lower(), str(row.get("url", ""))))
    by_source: dict[str, int] = {}
    for row in all_rows:
        for source in row["sources"]:
            by_source[source] = by_source.get(source, 0) + 1

    write_json(
        ARCHIVE_DIR / "all-apis.json",
        {
            "description": "Unfiltered archive of API directory entries aggregated from independent sources",
            "built": datetime.date.today().isoformat(),
            "count": len(all_rows),
            "source_counts": dict(sorted(by_source.items())),
            "apis": all_rows,
        },
    )
    fields = [
        "host", "name", "url", "description", "category", "auth", "https", "cors",
        "endpoint", "swagger_url", "spec_page", "access", "version", "sources",
    ]
    csv_rows = []
    for row in all_rows:
        flat = {field: row.get(field, "") for field in fields}
        flat["sources"] = ";".join(row.get("sources") or [])
        flat["description"] = re.sub(r"\s+", " ", str(flat["description"]))[:2000]
        csv_rows.append(flat)
    write_csv(ARCHIVE_DIR / "all-apis.csv", fields, csv_rows)

    (ARCHIVE_SOURCES_DIR / "public-apis.md").write_text(
        _source_markdown("public-apis/public-apis — all entries", PUBLIC_APIS[1], public_apis_all, "table"), encoding="utf-8"
    )
    (ARCHIVE_SOURCES_DIR / "public-api-lists.md").write_text(
        _source_markdown("public-api-lists/public-api-lists — all entries", PUBLIC_API_LISTS[1], public_api_lists_all, "table"), encoding="utf-8"
    )
    (ARCHIVE_SOURCES_DIR / "n0shake-public-apis.md").write_text(
        _source_markdown("n0shake/Public-APIs — all entries", NOSHAKE[1], noshake, "access"), encoding="utf-8"
    )
    (ARCHIVE_SOURCES_DIR / "apisguru-openapi.md").write_text(
        _source_markdown("APIs.guru openapi-directory — all entries", APIS_GURU[1], apis_guru, "openapi"), encoding="utf-8"
    )
    (ARCHIVE_SOURCES_DIR / "keyless-apis.md").write_text(
        _source_markdown("keyless-apis local snapshot — all entries", "catalog/sources/keyless-apis.json", keyless_rows, "keyless"), encoding="utf-8"
    )

    counts = {
        "public-apis": len(public_apis_all),
        "public-api-lists": len(public_api_lists_all),
        "n0shake": len(noshake),
        "apisguru": len(apis_guru),
        "keyless": len(keyless_rows),
    }
    total = len(all_rows)
    readme = f"""# archive

Unfiltered archive of every API directory entry collected from {len(counts)} independent sources.
Built {datetime.date.today().isoformat()}.

## Totals

| Source | Entries | Raw snapshot | Readable index |
|---|---:|---|---|
| [public-apis/public-apis](https://github.com/public-apis/public-apis) | {counts['public-apis']:,} | `catalog/sources/public-apis-all.json` | [`by-source/public-apis.md`](by-source/public-apis.md) |
| [public-api-lists/public-api-lists](https://github.com/public-api-lists/public-api-lists) | {counts['public-api-lists']:,} | `catalog/sources/public-api-lists.json` | [`by-source/public-api-lists.md`](by-source/public-api-lists.md) |
| [n0shake/Public-APIs](https://github.com/n0shake/Public-APIs) | {counts['n0shake']:,} | `catalog/sources/n0shake-public-apis.json` | [`by-source/n0shake-public-apis.md`](by-source/n0shake-public-apis.md) |
| [APIs.guru openapi-directory](https://github.com/APIs-guru/openapi-directory) | {counts['apisguru']:,} | `catalog/sources/apisguru-openapi.json` | [`by-source/apisguru-openapi.md`](by-source/apisguru-openapi.md) |
| keyless-apis local snapshot | {counts['keyless']:,} | `catalog/sources/keyless-apis.json` | [`by-source/keyless-apis.md`](by-source/keyless-apis.md) |

## Merged archive

- [`all-apis.json`](all-apis.json) — {total:,} unique entries across all sources, with `sources`, `host`, `auth`, `https`, `category`, `description`, plus per-source extras (`swagger_url`, `endpoint`, `access`, …)
- [`all-apis.csv`](all-apis.csv) — spreadsheet-friendly flat view of the same rows
- [`query.py`](query.py) — local search over `all-apis.json`

```bash
python3 archive/query.py weather --limit 20
python3 archive/query.py --auth No --category Finance --limit 20
```

Dedupe key is `(host, name, endpoint)`, so the same API listed by multiple sources is merged and all sources are kept in `sources`.

## Coverage

- Includes **all auth types**, not just keyless: `No`, `apiKey`, `OAuth`, `X-Mashape-Key`, `User-Agent`, unknown, paid and open-source.
- `catalog/noauth-https.json` remains the filtered keyless+HTTPS index.
- Runnable live-tested clients live under `endpoints/`.

## Rebuild

```bash
python3 catalog/refresh.py
```

The `keyless-apis` snapshot is local/static and preserved between refreshes.
"""
    (ARCHIVE_DIR / "README.md").write_text(readme, encoding="utf-8")
    return {"total": total, **counts}


def main() -> int:
    SOURCES_DIR.mkdir(parents=True, exist_ok=True)

    public_apis_md = fetch(PUBLIC_APIS[1])
    public_apis_all = _table_rows(public_apis_md, auth_column=True)
    public_apis = [row for row in public_apis_all if row["auth"].lower() == "no" and row["https"] == "Yes"]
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
        SOURCES_DIR / "public-apis-all.json",
        {"source": PUBLIC_APIS[0], "url": PUBLIC_APIS[1], "filter": "none (all rows)", "count": len(public_apis_all), "apis": public_apis_all},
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

    keyless_path = SOURCES_DIR / "keyless-apis.json"
    keyless_rows = json.loads(keyless_path.read_text(encoding="utf-8")).get("apis", []) if keyless_path.exists() else []
    archive = build_archive(public_apis_all, public_api_lists_all, noshake, apis_guru, keyless_rows)

    print(
        f"public-apis={len(public_apis)}/{len(public_apis_all)} public-api-lists={len(public_api_lists_all)} "
        f"(noauth+https={len(public_api_lists_noauth)}) n0shake={len(noshake)} "
        f"apisguru={len(apis_guru)} keyless={len(keyless_rows)} merged-noauth={len(merged_rows)} "
        f"archive={archive['total']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
