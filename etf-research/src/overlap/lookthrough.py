"""Phase 4b: overlap and look-through.

Two independent overlap measures, reported side by side and never merged:

  1. MEASURED name overlap - sum over shared top-holdings of min(w_i, w_j).
     Only available where both funds have retrieved holdings. It is a LOWER
     BOUND: only the top handful of names were retrievable, so real overlap is
     always at least this large.

  2. MODELLED exposure overlap - cosine similarity of the hand-mapped exposure
     vectors in research/raw/exposure_vectors.json. Available for every pair,
     but it is a model of economic similarity, not of shared shares.

Portfolio look-through aggregates holdings, countries and sectors across a
weighted ETF set and reports COVERAGE - the share of portfolio weight for which
data actually existed. Every concentration figure is stated twice: once over the
covered portion, once over the whole portfolio. Without that, a portfolio with
40% missing data looks deceptively concentrated or deceptively diversified.
"""
import csv
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import RAW, NORMALIZED, OUTPUTS

WARN = {
    "single_company_max": 5.0,
    "country_max": 40.0,
    "sector_max": 30.0,
    "usa_max": 50.0,
    "china_max": 20.0,
    "real_estate_max": 15.0,
}

# Canonical holding names so that "TSMC", "Taiwan Semiconductor Manufacturing Co
# Ltd ADR" and "TSMC ADR" aggregate into one line.
ALIASES = {
    "tsmc adr": "TSMC", "taiwan semiconductor manufacturing co ltd adr": "TSMC",
    "taiwan semiconductor": "TSMC", "tsmc": "TSMC",
    "asml adr": "ASML", "asml holding nv adr": "ASML", "asml": "ASML",
    "nvidia corp": "NVIDIA", "nvidia": "NVIDIA",
    "alphabet a": "Alphabet", "alphabet c": "Alphabet",
    "samsung electronics": "Samsung Electronics",
    "advanced micro devices inc": "AMD", "amd": "AMD",
    "micron technology inc": "Micron", "micron": "Micron",
    "petroleo brasileiro pref sa": "Petrobras", "petrobras pref": "Petrobras",
    "cia vale do rio doce sh": "Vale", "vale": "Vale",
}


def canon(name):
    return ALIASES.get(str(name).strip().lower(), str(name).strip())


def load():
    with open(NORMALIZED / "etf_universe.json") as fh:
        uni = {e["id"]: e for e in json.load(fh)["etfs"]}
    with open(RAW / "exposure_vectors.json") as fh:
        vec = json.load(fh)
    with open(RAW / "dimension_geography.json") as fh:
        geo = json.load(fh)
    return uni, vec, geo


def modelled_geography(portfolio, vec, geo):
    """MODELLED country / region / sector weights for the FULL portfolio.

    Built by pushing each ETF's exposure vector through the dimension->country
    and dimension->sector maps. Covers 100% of any portfolio whose ETFs have an
    exposure vector, which is what makes the concentration tests answerable at
    all. It is a model of what the funds own economically, not a read of their
    holdings files, and is reported separately from the measured look-through
    everywhere it appears.
    """
    V, dims = vec["vectors"], vec["dimensions"]
    ctry, sect, covered = {}, {}, 0.0
    for eid, w in portfolio:
        if eid not in V:
            continue
        covered += w
        for dim, dw in V[eid].items():
            contrib = w * dw
            for c, cw in geo["country"].get(dim, {}).items():
                ctry[c] = ctry.get(c, 0.0) + contrib * cw / 100.0
            for sname, sw in geo["sector"].get(dim, {}).items():
                sect[sname] = sect.get(sname, 0.0) + contrib * sw / 100.0
    region = {}
    for c, v in ctry.items():
        r = geo["region_of_country"].get(c, "Unclassified")
        region[r] = region.get(r, 0.0) + v
    rnd = lambda d: {k: round(v, 2) for k, v in sorted(d.items(), key=lambda kv: -kv[1])}
    return {"model_coverage_pct": round(covered, 2), "country": rnd(ctry),
            "region": rnd(region), "sector": rnd(sect),
            "basis": "MODELLED from research/raw/exposure_vectors.json x "
                     "research/raw/dimension_geography.json. Not measured holdings data."}


def cosine(a, b, dims):
    va = [a.get(d, 0.0) for d in dims]
    vb = [b.get(d, 0.0) for d in dims]
    num = sum(x * y for x, y in zip(va, vb))
    da = math.sqrt(sum(x * x for x in va))
    db = math.sqrt(sum(y * y for y in vb))
    return round(num / (da * db), 4) if da and db else 0.0


def measured_overlap(e1, e2):
    """Lower-bound shared-name overlap from retrieved top holdings."""
    h1, h2 = e1.get("top_holdings"), e2.get("top_holdings")
    if not h1 or not h2:
        return None
    d1 = {canon(n): (w or 0.0) for n, w in h1}
    d2 = {canon(n): (w or 0.0) for n, w in h2}
    shared = set(d1) & set(d2)
    if not shared:
        return 0.0
    return round(sum(min(d1[k], d2[k]) for k in shared), 3)


def overlap_matrix(uni, vec):
    dims, vectors = vec["dimensions"], vec["vectors"]
    ids = sorted(vectors)
    rows = []
    for a in ids:
        row = {"etf": a}
        for b in ids:
            if a == b:
                row[b] = 1.0
                continue
            row[b] = cosine(vectors[a], vectors[b], dims)
        rows.append(row)
    with open(OUTPUTS / "overlap_matrix.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["etf"] + ids)
        w.writeheader()
        w.writerows(rows)

    pairs = []
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            m = measured_overlap(uni.get(a, {}), uni.get(b, {}))
            pairs.append({
                "a": a, "b": b,
                "modelled_exposure_overlap": cosine(vectors[a], vectors[b], dims),
                "measured_name_overlap_pct_lower_bound": m,
                "measured_available": m is not None,
                "model_confidence": min(vec["confidence_by_etf"].get(a, "low"),
                                        vec["confidence_by_etf"].get(b, "low"),
                                        key=lambda c: ["low", "medium", "high"].index(c)),
            })
    pairs.sort(key=lambda p: -p["modelled_exposure_overlap"])
    with open(NORMALIZED / "overlap_pairs.json", "w") as fh:
        json.dump(pairs, fh, indent=2)
    return rows, pairs


def portfolio_lookthrough(portfolio, uni):
    """portfolio: list of (etf_id, weight_pct). Returns look-through aggregates
    plus explicit coverage figures."""
    hold, ctry, sect = {}, {}, {}
    cov_h = cov_c = cov_s = 0.0
    total = sum(w for _, w in portfolio)

    for eid, w in portfolio:
        e = uni.get(eid)
        if not e:
            continue
        th = e.get("top_holdings")
        if th:
            cov_h += w
            for name, hw in th:
                if hw is None:
                    continue
                hold[canon(name)] = hold.get(canon(name), 0.0) + w * hw / 100.0
        cw = e.get("country_weights")
        if cw and isinstance(cw, dict):
            cov_c += w
            for c, v in cw.items():
                ctry[c] = ctry.get(c, 0.0) + w * v / 100.0
        sw = e.get("sector_weights")
        if sw and isinstance(sw, dict) and not any(k.startswith("_") for k in sw):
            cov_s += w
            for s, v in sw.items():
                sect[s] = sect.get(s, 0.0) + w * v / 100.0

    def scale(d, cov):
        """Return both the raw portfolio-level figure and the figure as a share
        of the covered portion."""
        return {k: {"pct_of_portfolio": round(v, 3),
                    "pct_of_covered": round(v / cov * 100.0, 3) if cov else None}
                for k, v in sorted(d.items(), key=lambda kv: -kv[1])}

    return {
        "portfolio_weight_total": round(total, 2),
        "coverage": {
            "holdings_pct": round(cov_h, 2),
            "country_pct": round(cov_c, 2),
            "sector_pct": round(cov_s, 2),
        },
        "top_lookthrough_holdings": dict(list(scale(hold, cov_h).items())[:20]),
        "country_weights": scale(ctry, cov_c),
        "sector_weights": scale(sect, cov_s),
        "sector_taxonomy_warning": "Sector figures mix GICS, ICB and vendor taxonomies across funds and are indicative only.",
    }


def check_modelled_warnings(mg, portfolio, uni):
    """Concentration tests run against the MODELLED geography, which covers the
    whole portfolio. These are the tests the brief actually asks for."""
    out = []
    for c, p in mg["country"].items():
        if c.startswith("OTHER"):
            continue
        if c == "US" and p > WARN["usa_max"]:
            out.append(f"[modelled] USA {p:.1f}% > {WARN['usa_max']}%.")
        elif c == "CN" and p > WARN["china_max"]:
            out.append(f"[modelled] CHINA {p:.1f}% > {WARN['china_max']}%.")
        elif p > WARN["country_max"]:
            out.append(f"[modelled] COUNTRY {c} {p:.1f}% > {WARN['country_max']}%.")
    for s_, p in mg["sector"].items():
        if p > WARN["sector_max"]:
            out.append(f"[modelled] SECTOR {s_} {p:.1f}% > {WARN['sector_max']}%.")
    re_w = sum(w for eid, w in portfolio
               if uni.get(eid, {}).get("sub_bucket") in ("real_estate", "infrastructure"))
    if re_w > WARN["real_estate_max"]:
        out.append(f"[modelled] REAL ESTATE / INFRA {re_w:.1f}% > {WARN['real_estate_max']}%.")
    return out


def check_warnings(lt, portfolio, uni):
    out = []
    cov = lt["coverage"]

    for name, d in lt["top_lookthrough_holdings"].items():
        if d["pct_of_portfolio"] > WARN["single_company_max"]:
            out.append(f"SINGLE COMPANY: {name} at {d['pct_of_portfolio']:.2f}% of portfolio "
                       f"(threshold {WARN['single_company_max']}%).")
    if cov["holdings_pct"] < 60:
        out.append(f"HOLDINGS COVERAGE ONLY {cov['holdings_pct']:.0f}% - the single-company "
                   f"figures above are lower bounds. True concentration is higher, possibly much higher.")

    for c, d in lt["country_weights"].items():
        p = d["pct_of_portfolio"]
        if c == "US" and p > WARN["usa_max"]:
            out.append(f"USA: {p:.1f}% (threshold {WARN['usa_max']}%).")
        elif c == "CN" and p > WARN["china_max"]:
            out.append(f"CHINA: {p:.1f}% (threshold {WARN['china_max']}%).")
        elif c != "OTHER" and p > WARN["country_max"]:
            out.append(f"COUNTRY {c}: {p:.1f}% (threshold {WARN['country_max']}%).")
    if cov["country_pct"] < 60:
        out.append(f"COUNTRY COVERAGE ONLY {cov['country_pct']:.0f}% - country figures are "
                   f"lower bounds and the USA/China tests are NOT conclusive.")

    for s, d in lt["sector_weights"].items():
        if d["pct_of_portfolio"] > WARN["sector_max"]:
            out.append(f"SECTOR {s}: {d['pct_of_portfolio']:.1f}% (threshold {WARN['sector_max']}%).")

    re_w = sum(w for eid, w in portfolio
               if uni.get(eid, {}).get("sub_bucket") in ("real_estate", "infrastructure"))
    if re_w > WARN["real_estate_max"]:
        out.append(f"REAL ESTATE / INFRA: {re_w:.1f}% (threshold {WARN['real_estate_max']}%).")
    return out


def main():
    uni, vec, geo = load()
    rows, pairs = overlap_matrix(uni, vec)
    print(f"overlap matrix: {len(rows)}x{len(rows)} written to outputs/overlap_matrix.csv")
    print("\nhighest modelled exposure overlap (top 12):")
    for p in pairs[:12]:
        m = p["measured_name_overlap_pct_lower_bound"]
        ms = f"{m:.2f}%" if m is not None else "n/a"
        print(f"  {p['a']:<11} x {p['b']:<11} model={p['modelled_exposure_overlap']:.3f}  measured={ms}")
    return uni, vec, geo


if __name__ == "__main__":
    main()
