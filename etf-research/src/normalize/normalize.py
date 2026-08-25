"""Phase 3: normalise the hand-curated raw files into one flat universe plus a
data-quality report.

Deliberately does NOT fill gaps. A missing value stays missing and shows up in
outputs/data_gaps.md. The only derived values are explicitly labelled as such.
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from src.paths import RAW, NORMALIZED, OUTPUTS, SOURCES
from src.normalize.schema import (
    unwrap, CONFIDENCE_SCORE, SCALAR_FIELDS, STRUCT_FIELDS,
    CORE_FIELDS, LOOKTHROUGH_FIELDS,
)

BUCKET_FILES = [
    "core_quality.json",
    "emerging_markets.json",
    "china_asia.json",
    "thematic.json",
    "income_realassets.json",
]

# Assumed FX used only where a raw record explicitly says a value was derived.
# Recorded here so the assumption is visible rather than buried.
EUR_PER_USD = 0.856


def load_sources():
    with open(SOURCES / "sources.json") as fh:
        return json.load(fh)


def normalise_etf(rec, bucket, bucket_label):
    out = {
        "id": rec["id"],
        "bucket": bucket,
        "bucket_label": bucket_label,
        "sub_bucket": rec.get("sub_bucket", bucket),
        "name": rec["name"],
        "isin": rec["isin"],
        "ticker": rec.get("ticker"),
        "provider": rec.get("provider"),
        "index": rec.get("index"),
        "ucits": rec.get("ucits"),
        "domicile": rec.get("domicile"),
        "trade_ccy": rec.get("trade_ccy", []),
        "exchanges": rec.get("exchanges", []),
        "role": rec.get("role"),
        "methodology": rec.get("methodology"),
        "note": rec.get("note"),
        "segment_note": rec.get("segment_note"),
        "availability_flag": rec.get("availability_flag"),
        "provenance": {},
        "gaps": [],
        "conflicts": [],
    }

    for f in SCALAR_FIELDS + STRUCT_FIELDS:
        if f not in rec:
            out[f] = None
            continue
        val, prov = unwrap(rec[f])
        out[f] = val
        out["provenance"][f] = prov
        if prov.get("confidence") == "missing" or val is None:
            out["gaps"].append({"field": f, "note": prov.get("note")})
        if prov.get("note") and "CONFLICT" in str(prov["note"]).upper():
            out["conflicts"].append({"field": f, "note": prov["note"]})

    # AUM harmonisation. If only USD is present, derive EUR and label it.
    if out.get("aum_eur_m") is None and out.get("aum_usd_m") is not None:
        out["aum_eur_m"] = round(out["aum_usd_m"] * EUR_PER_USD, 1)
        out["provenance"]["aum_eur_m"] = {
            "value": out["aum_eur_m"],
            "source": "derived",
            "retrieval_date": out["provenance"].get("aum_usd_m", {}).get("retrieval_date"),
            "data_date": out["provenance"].get("aum_usd_m", {}).get("data_date"),
            "confidence": "low",
            "note": f"DERIVED from aum_usd_m at an assumed {EUR_PER_USD} EUR/USD. Not a reported figure.",
        }

    metrics = {}
    for k, v in (rec.get("metrics") or {}).items():
        val, prov = unwrap(v)
        metrics[k] = val
        out["provenance"][f"metrics.{k}"] = prov
        if val is None:
            out["gaps"].append({"field": f"metrics.{k}", "note": prov.get("note")})
    out["metrics"] = metrics

    conc = {}
    for k, v in (rec.get("concentration") or {}).items():
        val, prov = unwrap(v)
        conc[k] = val
        out["provenance"][f"concentration.{k}"] = prov
    out["concentration"] = conc

    # Data quality scores.
    provs = [p for p in out["provenance"].values() if p]
    if provs:
        out["dq_mean_confidence"] = round(
            sum(CONFIDENCE_SCORE.get(p.get("confidence", "missing"), 0.0) for p in provs)
            / len(provs), 3)
    else:
        out["dq_mean_confidence"] = 0.0

    have_core = sum(
        1 for f in CORE_FIELDS
        if out.get(f) is not None or (f == "aum" and out.get("aum_eur_m") is not None)
        or (f in ("domicile", "index") and rec.get(f))
    )
    out["dq_core_completeness"] = round(have_core / len(CORE_FIELDS), 3)
    out["dq_lookthrough_completeness"] = round(
        sum(1 for f in LOOKTHROUGH_FIELDS if out.get(f)) / len(LOOKTHROUGH_FIELDS), 3)
    out["dq_gap_count"] = len(out["gaps"])
    return out


def main():
    universe, sources = [], load_sources()
    for fname in BUCKET_FILES:
        with open(RAW / fname) as fh:
            blob = json.load(fh)
        for rec in blob["etfs"]:
            universe.append(normalise_etf(rec, blob["bucket"], blob["bucket_label"]))

    with open(NORMALIZED / "etf_universe.json", "w") as fh:
        json.dump({"retrieval_session": json.load(open(SOURCES / "sources.json"))["retrieval_session"],
                   "n_etfs": len(universe), "etfs": universe}, fh, indent=2)

    cols = ["id", "name", "isin", "ticker", "provider", "index", "ucits", "domicile",
            "bucket", "sub_bucket", "role", "ter", "aum_eur_m", "dist_policy",
            "replication", "n_holdings", "inception", "trade_ccy", "exchanges",
            "dq_mean_confidence", "dq_core_completeness", "dq_lookthrough_completeness",
            "dq_gap_count", "availability_flag"]
    with open(OUTPUTS / "etf_universe.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for e in sorted(universe, key=lambda x: (x["bucket"], x["id"])):
            w.writerow([
                "|".join(e[c]) if isinstance(e.get(c), list) else
                ("" if e.get(c) is None else e.get(c))
                for c in cols
            ])

    # Gap + conflict report.
    lines = ["# Offene Datenluecken und Quellenkonflikte", "",
             f"Automatisch erzeugt aus `research/raw/` durch `src/normalize/normalize.py`. "
             f"{len(universe)} ETFs im Universum.", ""]
    sess = json.load(open(SOURCES / "sources.json"))["retrieval_session"]
    lines += ["## Strukturelle Restriktion dieser Datenerhebung", "",
              f"- **Datum:** {sess['date']}", f"- **Kanal:** {sess['channel']}",
              f"- **Limitation:** {sess['limitation']}", ""]

    conflicts = [(e, c) for e in universe for c in e["conflicts"]]
    lines += ["## Quellenkonflikte (widerspruechliche Werte, nicht aufloesbar)", ""]
    if conflicts:
        for e, c in conflicts:
            lines.append(f"- **{e['id']} / {c['field']}** — {c['note']}")
    else:
        lines.append("- Keine.")
    lines.append("")

    lines += ["## Fehlende Pflichtfelder je ETF", "",
              "| ETF | Bucket | fehlende Felder | Ø Konfidenz | Look-through Vollstaendigkeit |",
              "|---|---|---|---|---|"]
    for e in sorted(universe, key=lambda x: -x["dq_gap_count"]):
        if not e["gaps"]:
            continue
        flds = ", ".join(sorted({g["field"] for g in e["gaps"]}))
        lines.append(f"| {e['id']} | {e['bucket']} | {flds} | {e['dq_mean_confidence']} | "
                     f"{e['dq_lookthrough_completeness']} |")
    lines.append("")

    worst = [e for e in universe if e["dq_lookthrough_completeness"] < 0.34]
    lines += ["## ETFs ohne verwertbare Look-through-Daten", "",
              "Fuer diese Positionen kann die Overlap-Analyse **keine** Aussage treffen. "
              "Jede Konzentrationszahl, die sie enthaelt, ist entsprechend unvollstaendig.", ""]
    for e in sorted(worst, key=lambda x: x["id"]):
        lines.append(f"- `{e['id']}` — {e['name']}")
    lines.append("")

    avail = [e for e in universe if e.get("availability_flag")]
    lines += ["## Handelbarkeit / Sparplanfaehigkeit — requires manual verification", ""]
    for e in avail:
        lines.append(f"- **{e['id']}** ({e['provider']}): {e['availability_flag']}")
    lines.append("")

    with open(OUTPUTS / "data_gaps.md", "w") as fh:
        fh.write("\n".join(lines))

    print(f"normalized {len(universe)} ETFs")
    print(f"  gaps total       : {sum(e['dq_gap_count'] for e in universe)}")
    print(f"  conflicts        : {len(conflicts)}")
    print(f"  mean confidence  : {round(sum(e['dq_mean_confidence'] for e in universe)/len(universe),3)}")
    return universe


if __name__ == "__main__":
    main()
