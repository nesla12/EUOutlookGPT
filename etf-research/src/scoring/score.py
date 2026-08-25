"""Phase 4a: bucket scoring.

Composite = weighted sum of seven 0-10 sub-scores, weights fixed by the brief.
Risk axes are reported alongside and deliberately NOT netted in - a bucket that
scores well on demand and badly on hype risk must show both numbers.

Also computes an expected-total-return decomposition:

    ETR ~ dividend yield + sustainable EPS/FCF growth +/- valuation mean reversion

as a RANGE, not a point estimate. Where an input is unknown it stays unknown and
the range widens instead of a number being invented.
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import RAW, OUTPUTS, NORMALIZED

# Expected-total-return inputs, per bucket, expressed as (low, high) ranges in
# percent per annum over a 10-20 year horizon. Every line is an ASSUMPTION and
# is labelled as such; the point of the range is to refuse false precision.
ETR_INPUTS = {
    "global_quality_growth": {
        "yield": (1.4, 1.8), "growth": (5.0, 7.5), "rerating": (-2.5, 0.0),
        "basis": "Yield from a ~1.5% MSCI World level. Growth from long-run DM nominal EPS. De-rating drag assumes 18.5-19.4x forward compresses toward a high-teens long-run mean over 10-20y; the upper bound assumes no compression."},
    "em_broad": {
        "yield": (2.5, 3.2), "growth": (6.0, 9.0), "rerating": (0.0, 2.5),
        "basis": "Positive re-rating term is the ONLY one in the table, and it is earned: 11.7x forward at a ~40% discount to DM versus a ~25% long-run average discount. Closing half that gap over 15 years is roughly +1.3%/yr. Upper bound assumes full mean reversion."},
    "china_asia_industrial": {
        "yield": (2.0, 3.0), "growth": (4.0, 9.0), "rerating": (-1.0, 3.0),
        "basis": "Widest growth range in the table and honestly so. Industrial capability is real; whether it converts into per-share earnings for foreign minority holders is the open question. Re-rating range spans continued discount to partial normalisation."},
    "semiconductors": {
        "yield": (0.6, 1.0), "growth": (8.0, 14.0), "rerating": (-6.0, -1.0),
        "basis": "Highest growth AND the largest de-rating drag. At 38-40x (ASML) and 41-76x (Lam), a return to even a 25-30x sector multiple over 15 years costs several points a year. Growth must be exceptional just to offset it."},
    "robotics_automation": {
        "yield": (1.0, 1.8), "growth": (6.0, 10.0), "rerating": (-3.0, 0.0),
        "basis": "34.5x trailing on RBOT implies a de-rating drag. ROBO's multiple was not retrieved, which widens the uncertainty rather than narrowing it."},
    "electrification_grid": {
        "yield": (1.5, 2.5), "growth": (7.0, 11.0), "rerating": (-3.0, 0.5),
        "basis": "Backlog-supported growth from a physically constrained supply base. Multiples have re-rated but not to semicap levels; the drag term is correspondingly smaller. LOW CONFIDENCE - no fund-level multiple was retrieved."},
    "critical_materials": {
        "yield": (2.5, 4.0), "growth": (2.0, 7.0), "rerating": (-4.0, 2.0),
        "basis": "Growth is really commodity price times volume minus cost inflation, and mining's long-run return on capital is poor. Both tails are fat. Do not read the midpoint as an expectation."},
    "dividend_value": {
        "yield": (4.0, 5.5), "growth": (0.5, 3.0), "rerating": (0.0, 2.0),
        "basis": "The clearest illustration of the brief's hypothesis: a high yield term with an EPS growth term near zero. 11.5x P/E and 1.14x P/B leave room for re-rating, but SEDY's realised 5-year 4.06% annualised shows the growth term is genuinely this weak."},
    "real_assets": {
        "yield": (2.5, 3.5), "growth": (1.5, 4.0), "rerating": (-1.0, 2.5),
        "basis": "Rent growth plus modest development. Re-rating optionality if rates fall from current levels; symmetric risk if they do not."},
}


def composite(bucket, weights):
    s = bucket["scores"]
    total = sum(s[k]["v"] * w for k, w in weights.items())
    conf = {"missing": 0.0, "low": 0.34, "medium": 0.67, "high": 1.0}
    wconf = sum(conf.get(s[k].get("c", "low"), 0.34) * w for k, w in weights.items())
    return round(total, 3), round(wconf, 3)


def etr(bucket_key):
    a = ETR_INPUTS[bucket_key]
    lo = a["yield"][0] + a["growth"][0] + a["rerating"][0]
    hi = a["yield"][1] + a["growth"][1] + a["rerating"][1]
    return round(lo, 2), round(hi, 2), round(hi - lo, 2), a


def main():
    with open(RAW / "bucket_assessments.json") as fh:
        blob = json.load(fh)
    weights, axes = blob["weights"], blob["risk_axes"]

    rows, detail = [], {}
    for key, b in blob["buckets"].items():
        total, wconf = composite(b, weights)
        lo, hi, width, a = etr(key)
        row = {
            "bucket": key, "label": b["label"],
            "primary_etfs": "|".join(b["primary_etfs"]),
            **{k: b["scores"][k]["v"] for k in weights},
            "composite_score": total,
            "evidence_confidence": wconf,
            **{k: b["risks"][k] for k in axes},
            "risk_sum": sum(b["risks"][k] for k in axes),
            "etr_low_pct": lo, "etr_high_pct": hi, "etr_uncertainty_width_pct": width,
        }
        rows.append(row)
        detail[key] = {"scores": b["scores"], "risks": b["risks"], "etr_basis": a["basis"],
                       "etr": {"yield": a["yield"], "growth": a["growth"], "rerating": a["rerating"],
                               "range_pct": [lo, hi]}}

    rows.sort(key=lambda r: -r["composite_score"])
    cols = list(rows[0].keys())
    with open(OUTPUTS / "etf_scores.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    with open(NORMALIZED / "bucket_scores.json", "w") as fh:
        json.dump({"weights": weights, "risk_axes": axes, "ranking": rows, "detail": detail},
                  fh, indent=2)

    print(f"{'bucket':<26}{'score':>7}{'conf':>7}{'ETR range %':>16}{'risk':>7}")
    for r in rows:
        print(f"{r['bucket']:<26}{r['composite_score']:>7.2f}{r['evidence_confidence']:>7.2f}"
              f"{r['etr_low_pct']:>8.1f} to {r['etr_high_pct']:<5.1f}{r['risk_sum']:>5}")
    return rows


if __name__ == "__main__":
    main()
