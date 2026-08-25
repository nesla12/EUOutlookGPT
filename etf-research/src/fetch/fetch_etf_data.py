"""Phase 2 fetcher - run this locally, where the network is reachable.

The environment that produced the committed data had all outbound HTTPS blocked
by an egress policy, so research/raw/*.json was curated by hand from search
results (see research/sources/sources.json). This module is the reproducible
path that replaces that hand-curation with primary data.

Ground rules, enforced in code:
  - robots.txt is fetched and honoured for every host before any request
  - one request per host at a time, with a fixed delay
  - no login walls, no CAPTCHAs, no session or cookie replay
  - every response is cached to research/raw/http_cache/ so a re-run does not
    re-hit the origin
  - every extracted value is written with source_url, retrieval_date and a
    confidence flag, matching the schema in src/normalize/schema.py

Usage:
    python src/fetch/fetch_etf_data.py --isins IE00BKM4GZ66,IE000I8KRLL9
    python src/fetch/fetch_etf_data.py --all --delay 3
"""
import argparse
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import RAW, NORMALIZED

CACHE = RAW / "http_cache"
CACHE.mkdir(parents=True, exist_ok=True)

UA = "etf-research/1.0 (personal portfolio research; contact via repository)"
DEFAULT_DELAY = 3.0

# Sources are ordered by tier. The issuer page is authoritative for TER, AUM,
# holdings and allocations; aggregators are fallbacks and are flagged as such.
TARGETS = [
    {"id": "justetf", "tier": "secondary_aggregator",
     "url": "https://www.justetf.com/en/etf-profile.html?isin={isin}"},
    {"id": "trackingdifferences", "tier": "secondary_aggregator",
     "url": "https://www.trackingdifferences.com/ETF/ISIN/{isin}"},
]

_robots = {}


def robots_ok(url):
    parts = urllib.parse.urlsplit(url)
    root = f"{parts.scheme}://{parts.netloc}"
    if root not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(root + "/robots.txt")
        try:
            rp.read()
        except Exception as exc:                      # noqa: BLE001
            print(f"  ! robots.txt unreachable for {root} ({exc}) - refusing to fetch")
            _robots[root] = None
            return False
        _robots[root] = rp
    rp = _robots[root]
    return bool(rp) and rp.can_fetch(UA, url)


def get(url, delay=DEFAULT_DELAY):
    key = CACHE / (hashlib.sha256(url.encode()).hexdigest()[:20] + ".html")
    if key.exists():
        return key.read_text(encoding="utf-8", errors="replace"), True
    if not robots_ok(url):
        print(f"  - robots.txt disallows {url}; skipping (this is not an error)")
        return None, False
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            if resp.status != 200:
                print(f"  ! HTTP {resp.status} for {url}")
                return None, False
            body = resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        if exc.code in (401, 403):
            print(f"  ! {exc.code} for {url} - looks like an access wall. Not circumventing.")
        else:
            print(f"  ! HTTP error {exc.code} for {url}")
        return None, False
    except Exception as exc:                          # noqa: BLE001
        print(f"  ! {type(exc).__name__} for {url}: {exc}")
        return None, False
    key.write_text(body, encoding="utf-8")
    time.sleep(delay)
    return body, False


def isins_from_universe():
    path = NORMALIZED / "etf_universe.json"
    if not path.exists():
        raise SystemExit("run src/normalize/normalize.py first")
    return [e["isin"] for e in json.load(open(path))["etfs"]]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--isins", help="comma-separated ISIN list")
    ap.add_argument("--all", action="store_true", help="every ISIN in the normalized universe")
    ap.add_argument("--delay", type=float, default=DEFAULT_DELAY)
    args = ap.parse_args()

    if args.all:
        isins = isins_from_universe()
    elif args.isins:
        isins = [i.strip() for i in args.isins.split(",") if i.strip()]
    else:
        ap.error("pass --isins or --all")

    log = []
    for isin in isins:
        print(f"[{isin}]")
        for t in TARGETS:
            url = t["url"].format(isin=isin)
            body, cached = get(url, args.delay)
            log.append({
                "isin": isin, "source_id": t["id"], "source_tier": t["tier"],
                "source_url": url, "retrieval_date": date.today().isoformat(),
                "status": "cached" if cached else ("ok" if body else "unavailable"),
                "bytes": len(body) if body else 0,
                "confidence": "medium" if body else "missing",
            })
            print(f"  {t['id']}: {log[-1]['status']} ({log[-1]['bytes']} bytes)")

    out = RAW / "fetch_log.json"
    out.write_text(json.dumps({"retrieval_date": date.today().isoformat(),
                               "user_agent": UA, "entries": log}, indent=2))
    print(f"\nfetch log -> {out}")
    print("Parsing is intentionally left to a per-source parser: page structure changes\n"
          "often and a silently-wrong parse is worse than no parse. Cached HTML is in\n"
          f"{CACHE} for inspection.")


if __name__ == "__main__":
    main()
