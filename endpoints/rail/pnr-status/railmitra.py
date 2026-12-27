#!/usr/bin/env python3
"""RailMitra PNR status client (stdlib only).

Usage:
    python3 railmitra.py <10-digit-PNR> [--json]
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

BASE_URL = "https://www.railmitra.com/pnr-status"
USER_AGENT = (
    "Mozilla/5.0 (Linux; Android 10; Pixel 7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36"
)


class RailMitraError(RuntimeError):
    pass


def _clean(value: str | None) -> str:
    if not value:
        return ""
    return re.sub(r"\s+", " ", html.unescape(value)).strip()


def _first(pattern: str, text: str, flags: int = re.S) -> str:
    m = re.search(pattern, text, flags)
    return _clean(m.group(1)) if m else ""


def fetch_pnr_html(pnr: str, timeout: float = 30.0) -> str:
    pnr = str(pnr).strip()
    if not re.fullmatch(r"\d{10}", pnr):
        raise ValueError("PNR must be exactly 10 digits")
    url = f"{BASE_URL}?{urllib.parse.urlencode({'pnr': pnr})}"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "en-IN,en;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", "replace")
    except urllib.error.URLError as exc:
        raise RailMitraError(f"request failed: {exc}") from exc


def parse_pnr(page: str) -> dict:
    if "pnr-result-section" not in page:
        title = _first(r"<title>\s*([^<]+)</title>", page)
        raise RailMitraError(title or "no PNR result section in response")

    result: dict = {
        "pnr": _first(r'badge-dark[^>]*>\s*(\d{10})\s*</span>', page),
        "train": _first(r'fa-train[^>]*></i>\s*(\d{4,5}\s+[^<]+?)\s*</strong>', page),
        "chart_status": _first(r'fa-clock-o[^>]*></i>\s*([^<]+?)\s*</span>', page),
        "duration": _first(r'pnr-duration[^>]*>\s*([^<]+?)\s*</small>', page),
        "class": "",
        "quota": "",
        "platform": "",
        "journey_date": "",
        "stations": [],
        "passengers": [],
    }
    for label, key in (
        ("Class", "class"),
        ("Quota", "quota"),
        ("Platform", "platform"),
        ("Date", "journey_date"),
    ):
        result[key] = _first(
            rf"{label}:\s*</span>\s*<strong[^>]*>\s*([^<]+?)\s*</strong>", page
        )

    station_re = re.compile(
        r'pnr-station-name[^>]*title="([^"]*)"[^>]*>\s*([^<]+?)\s*</h6>\s*'
        r'<div[^>]*pnr-time[^>]*>\s*([^<]+?)\s*</div>\s*'
        r'<small[^>]*>\s*([^<]+?)\s*</small>',
        re.S,
    )
    for title, name, time, date in station_re.findall(page):
        result["stations"].append(
            {"name": _clean(name) or _clean(title), "time": _clean(time), "date": _clean(date)}
        )

    pax_re = re.compile(
        r'<strong>\s*Passenger\s+(\d+)\s*</strong>\s*'
        r'<span[^>]*>\s*Booking:\s*([^<]+?)\s*</span>',
        re.S,
    )
    matches = list(pax_re.finditer(page))
    for idx, match in enumerate(matches):
        end = matches[idx + 1].start() if idx + 1 < len(matches) else match.end() + 600
        tail = page[match.end():min(end, match.end() + 600)]
        coach = re.search(r'badge-secondary[^>]*>\s*([^<]+?)\s*</span>', tail)
        current = re.search(r'</span>\s*<strong[^>]*>\s*([^<]+?)\s*</strong>', tail)
        result["passengers"].append(
            {
                "number": int(match.group(1)),
                "booking_status": _clean(match.group(2)),
                "coach": _clean(coach.group(1)) if coach else "",
                "current_status": _clean(current.group(1)) if current else "",
            }
        )

    if not result["pnr"] and not result["train"]:
        raise RailMitraError("PNR not found (RailMitra returned no result)")
    return result


def get_pnr(pnr: str) -> dict:
    return parse_pnr(fetch_pnr_html(pnr))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="PNR status via RailMitra")
    ap.add_argument("pnr", help="10-digit PNR number")
    ap.add_argument("--json", action="store_true", help="print raw JSON")
    args = ap.parse_args(argv)

    try:
        data = get_pnr(args.pnr)
    except (ValueError, RailMitraError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0

    print(f"PNR {data['pnr']}  |  {data['train']}  |  {data['chart_status']}")
    if len(data["stations"]) >= 2:
        a, b = data["stations"][0], data["stations"][1]
        print(f"{a['name']} {a['time']} ({a['date']}) -> {b['name']} {b['time']} ({b['date']})  [{data['duration']}]")
    print(f"Class {data['class']}  Quota {data['quota']}  Platform {data['platform']}  Date {data['journey_date']}")
    for p in data["passengers"]:
        coach = f" / {p['coach']}" if p["coach"] else ""
        print(f"  P{p['number']}: Booking {p['booking_status']}{coach} -> Current {p['current_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
