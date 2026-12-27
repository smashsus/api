#!/usr/bin/env python3
"""Validate archive/unofficial-endpoints.json (stdlib only)."""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
DATA = HERE / "unofficial-endpoints.json"
REQUIRED = {
    "id", "service", "category", "kind", "method", "url", "auth",
    "format", "description", "params", "notes", "client", "verified", "status",
}
KINDS = {"html-scrape", "internal-json-api", "signalr-websocket", "internal-text-endpoint"}
METHODS = {"GET", "POST", "WS"}
STATUSES = {"live", "stale", "dead"}


def main() -> int:
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    entries = payload.get("endpoints") or []
    errors: list[str] = []
    seen: set[str] = set()

    if payload.get("count") != len(entries):
        errors.append(f"count field {payload.get('count')} != {len(entries)} entries")

    for index, entry in enumerate(entries):
        label = entry.get("id") or f"#{index}"
        missing = REQUIRED - entry.keys()
        if missing:
            errors.append(f"{label}: missing fields {sorted(missing)}")
            continue
        if entry["id"] in seen:
            errors.append(f"{label}: duplicate id")
        seen.add(entry["id"])
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", entry["id"]):
            errors.append(f"{label}: id must be lowercase-kebab-case")
        if entry["kind"] not in KINDS:
            errors.append(f"{label}: unknown kind {entry['kind']!r}")
        if entry["method"] not in METHODS:
            errors.append(f"{label}: unknown method {entry['method']!r}")
        if entry["status"] not in STATUSES:
            errors.append(f"{label}: unknown status {entry['status']!r}")
        if entry["auth"] != "none":
            errors.append(f"{label}: archive is keyless; auth={entry['auth']!r}")
        if not entry["url"].startswith(("https://", "wss://")):
            errors.append(f"{label}: url must be https:// or wss://")
        try:
            datetime.date.fromisoformat(entry["verified"])
        except ValueError:
            errors.append(f"{label}: verified must be YYYY-MM-DD")
        if entry["client"] is not None:
            client_path = REPO / entry["client"]
            if not client_path.is_file():
                errors.append(f"{label}: client not found: {entry['client']}")

    status = "ok" if not errors else "failed"
    print(f"{status}: {len(entries)} entries, {len(errors)} problem(s)")
    for error in errors:
        print(f"  - {error}", file=sys.stderr)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
