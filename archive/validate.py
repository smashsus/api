#!/usr/bin/env python3
"""Validate archive/unofficial-endpoints.json and archive/keyless-apis.json (stdlib only)."""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
UNOFFICIAL = HERE / "unofficial-endpoints.json"
KEYLESS = HERE / "keyless-apis.json"
REQUIRED = {
    "id", "service", "category", "kind", "method", "url", "auth",
    "format", "description", "params", "notes", "client", "verified", "status",
}
KINDS = {"html-scrape", "internal-json-api", "signalr-websocket", "internal-text-endpoint"}
METHODS = {"GET", "POST", "WS"}
STATUSES = {"live", "stale", "dead"}
KEYLESS_REQUIRED = {
    "id", "service", "category", "base_url", "endpoint", "auth",
    "example", "description", "tested", "verified", "status",
}
KEYLESS_STATUSES = {"live", "rejected", "dead", "down", "catalog", "stale", "degraded", "unverified"}
ID_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def check_unofficial(errors: list[str]) -> int:
    payload = json.loads(UNOFFICIAL.read_text(encoding="utf-8"))
    entries = payload.get("endpoints") or []
    seen: set[str] = set()
    if payload.get("count") != len(entries):
        errors.append(f"unofficial: count field {payload.get('count')} != {len(entries)} entries")
    for index, entry in enumerate(entries):
        label = f"unofficial:{entry.get('id') or f'#{index}'}"
        missing = REQUIRED - entry.keys()
        if missing:
            errors.append(f"{label}: missing fields {sorted(missing)}")
            continue
        if entry["id"] in seen:
            errors.append(f"{label}: duplicate id")
        seen.add(entry["id"])
        if not ID_RE.fullmatch(entry["id"]):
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
            if not (REPO / entry["client"]).is_file():
                errors.append(f"{label}: client not found: {entry['client']}")
    return len(entries)


def check_keyless(errors: list[str]) -> int:
    payload = json.loads(KEYLESS.read_text(encoding="utf-8"))
    entries = payload.get("apis") or []
    seen: set[str] = set()
    if payload.get("count") != len(entries):
        errors.append(f"keyless: count field {payload.get('count')} != {len(entries)} entries")
    for index, entry in enumerate(entries):
        label = f"keyless:{entry.get('id') or f'#{index}'}"
        missing = KEYLESS_REQUIRED - entry.keys()
        if missing:
            errors.append(f"{label}: missing fields {sorted(missing)}")
            continue
        if entry["id"] in seen:
            errors.append(f"{label}: duplicate id")
        seen.add(entry["id"])
        if not ID_RE.fullmatch(entry["id"]):
            errors.append(f"{label}: id must be lowercase-kebab-case")
        if entry["status"] not in KEYLESS_STATUSES:
            errors.append(f"{label}: unknown status {entry['status']!r}")
        if not entry["base_url"].startswith(("https://", "http://")):
            errors.append(f"{label}: base_url must be http(s)://")
        if entry["status"] == "live" and entry.get("verified"):
            try:
                datetime.date.fromisoformat(entry["verified"])
            except ValueError:
                errors.append(f"{label}: verified must be YYYY-MM-DD")
            live = entry.get("live_check")
            if live is not None and not isinstance(live.get("http"), int):
                errors.append(f"{label}: live_check.http must be a number")
    return len(entries)


def main() -> int:
    errors: list[str] = []
    unofficial_count = check_unofficial(errors)
    keyless_count = check_keyless(errors)
    status = "ok" if not errors else "failed"
    print(f"{status}: {unofficial_count} unofficial entries, {keyless_count} keyless entries, {len(errors)} problem(s)")
    for error in errors:
        print(f"  - {error}", file=sys.stderr)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
