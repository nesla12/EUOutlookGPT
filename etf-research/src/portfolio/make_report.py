"""Phase 7: assemble outputs/final_recommendation.md.

Narrative lives in research/reports/narrative_final_de.md with {{TOKEN}} slots.
Every number in the finished report is injected from the pipeline, so the prose
and the CSVs cannot drift apart.
"""
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import NORMALIZED, OUTPUTS, REPORTS, RAW

FINAL = "5_final_recommendation"
PAC = "5b_final_directa_pac_variant"


def md_table(headers, rows):
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join("" if c is None else str(c) for c in r) + " |")
    return "\n".join(out)


def t_bucket_scores(bs):
    rows = [[i + 1, r["label"], f"**{r['composite_score']:.2f}**",
             r["structural_demand"], r["valuation"], r["moat_supply_constraint"],
             r["diversification_benefit"], r["geopolitical_resilience"],
             r["earnings_quality"], r["investability_etf_quality"],
             f"{r['evidence_confidence']:.2f}"]
            for i, r in enumerate(bs["ranking"])]
    return md_table(["#", "Bucket", "Score", "Struct. Demand 25%", "Valuation 20%",
                     "Moat 15%", "Diversif. 15%", "Geopol. 10%", "Earn.Qual. 10%",
                     "Investability 5%", "Evidenz-Konfidenz"], rows)


def t_risk(bs, axes):
    rows = [[r["label"]] + [r[a] for a in axes] + [r["risk_sum"]] for r in bs["ranking"]]
    return md_table(["Bucket"] + [a.replace("_", " ").title() for a in axes] + ["Summe"], rows)


def t_etr(bs, detail):
    rows = []
    for r in bs["ranking"]:
        d = detail[r["bucket"]]["etr"]
        rows.append([r["label"],
                     f"{d['yield'][0]:.1f}–{d['yield'][1]:.1f}",
                     f"{d['growth'][0]:.1f}–{d['growth'][1]:.1f}",
                     f"{d['rerating'][0]:+.1f}–{d['rerating'][1]:+.1f}",
                     f"**{r['etr_low_pct']:.1f}% bis {r['etr_high_pct']:.1f}%**",
                     f"{r['etr_uncertainty_width_pct']:.1f}pp"])
    return md_table(["Bucket", "Dividendenrendite %", "nachhaltiges EPS/FCF-Wachstum %",
                     "Bewertungs-Mean-Reversion %", "Erwartete Gesamtrendite p.a.",
                     "Unsicherheits-Spanne"], rows)


def t_scenarios(sc):
    order = ["1_balanced_total_return", "2_structural_growth",
             "3_contrarian_value_rotation", "4_barbell", FINAL, PAC]
    rows = []
    for k in order:
        s = sc[k]
        mg = s["modelled_geography"]
        rows.append([s["label"], s["n_positions"], f"{s['weighted_ter_pct']:.3f}%",
                     f"{s['internal_exposure_overlap']:.3f}",
                     f"{mg['country'].get('US', 0):.1f}%", f"{mg['country'].get('CN', 0):.1f}%",
                     f"{list(mg['sector'].items())[0][0]} {list(mg['sector'].items())[0][1]:.1f}%",
                     len(s["modelled_warnings"])])
    return md_table(["Szenario", "Positionen", "gew. TER", "interner Overlap",
                     "USA (modelliert)", "China (modelliert)", "groesster Sektor",
                     "Schwellen-Warnungen"], rows)


def t_alloc(sc, key, uni):
    s = sc[key]
    rows = []
    for r in s["savings_plan"]:
        e = uni[r["etf"]]
        rows.append([f"`{e['isin']}`", e["name"], e["ticker"], f"{e['ter']:.2f}%",
                     f"**{r['weight_pct']:.0f}%**", f"{r['eur_per_month_exact']:.0f} EUR",
                     r["execution_frequency"],
                     f"{r['eur_per_execution_rounded']:.0f} EUR"])
    tot = sum(r["eur_per_month_exact"] for r in s["savings_plan"])
    rows.append(["", "**Summe**", "", f"**{s['weighted_ter_pct']:.3f}%**", "**100%**",
                 f"**{tot:.0f} EUR**", "", ""])
    return md_table(["ISIN", "ETF", "Ticker", "TER", "Gewicht", "EUR/Monat",
                     "Ausfuehrung", "EUR je Ausfuehrung"], rows)


def t_geo(sc, key):
    s = sc[key]["modelled_geography"]
    c = md_table(["Land", "Gewicht (modelliert)"],
                 [[k, f"{v:.1f}%"] for k, v in list(s["country"].items())[:14]])
    r = md_table(["Region", "Gewicht (modelliert)"],
                 [[k, f"{v:.1f}%"] for k, v in s["region"].items()])
    se = md_table(["Sektor", "Gewicht (modelliert)"],
                  [[k, f"{v:.1f}%"] for k, v in s["sector"].items()])
    return c, r, se


def t_lookthrough(sc, key):
    lt = sc[key]["lookthrough"]
    rows = [[i + 1, n, f"{d['pct_of_portfolio']:.2f}%", f"{d['pct_of_covered']:.2f}%"]
            for i, (n, d) in enumerate(lt["top_lookthrough_holdings"].items())]
    return md_table(["#", "Unternehmen", "% des Gesamtportfolios (Untergrenze)",
                     "% des abgedeckten Teils"], rows), lt["coverage"]


def t_overlap(pairs, ids):
    sel = [p for p in pairs if p["a"] in ids and p["b"] in ids]
    sel.sort(key=lambda p: -p["modelled_exposure_overlap"])
    rows = [[p["a"], p["b"], f"{p['modelled_exposure_overlap']:.3f}",
             ("n/a" if p["measured_name_overlap_pct_lower_bound"] is None
              else f"{p['measured_name_overlap_pct_lower_bound']:.2f}%"),
             p["model_confidence"]] for p in sel]
    return md_table(["ETF A", "ETF B", "modellierter Exposure-Overlap",
                     "gemessener Namens-Overlap (Untergrenze)", "Modell-Konfidenz"], rows)


def t_warnings(sc, key):
    s = sc[key]
    w = s["modelled_warnings"] + s["warnings"]
    if not w:
        return "- Keine Schwellenwert-Ueberschreitung."
    return "\n".join(f"- {x}" for x in w)


def main():
    uni = {e["id"]: e for e in json.load(open(NORMALIZED / "etf_universe.json"))["etfs"]}
    bs = json.load(open(NORMALIZED / "bucket_scores.json"))
    sc = json.load(open(NORMALIZED / "scenarios.json"))
    pairs = json.load(open(NORMALIZED / "overlap_pairs.json"))

    final_ids = list(sc[FINAL]["weights"].keys())
    lt_tbl, cov = t_lookthrough(sc, FINAL)
    c_tbl, r_tbl, s_tbl = t_geo(sc, FINAL)
    pac_c, pac_r, pac_s = t_geo(sc, PAC)

    tokens = {
        "{{DATE}}": date.today().isoformat(),
        "{{N_ETFS}}": str(len(uni)),
        "{{TBL_BUCKET_SCORES}}": t_bucket_scores(bs),
        "{{TBL_RISK_AXES}}": t_risk(bs, bs["risk_axes"]),
        "{{TBL_ETR}}": t_etr(bs, bs["detail"]),
        "{{TBL_SCENARIOS}}": t_scenarios(sc),
        "{{TBL_FINAL_ALLOC}}": t_alloc(sc, FINAL, uni),
        "{{TBL_PAC_ALLOC}}": t_alloc(sc, PAC, uni),
        "{{TBL_FINAL_COUNTRY}}": c_tbl,
        "{{TBL_FINAL_REGION}}": r_tbl,
        "{{TBL_FINAL_SECTOR}}": s_tbl,
        "{{TBL_PAC_SECTOR}}": pac_s,
        "{{TBL_LOOKTHROUGH}}": lt_tbl,
        "{{COV_HOLDINGS}}": f"{cov['holdings_pct']:.0f}",
        "{{COV_COUNTRY}}": f"{cov['country_pct']:.0f}",
        "{{COV_SECTOR}}": f"{cov['sector_pct']:.0f}",
        "{{TBL_OVERLAP_FINAL}}": t_overlap(pairs, final_ids),
        "{{WARN_FINAL}}": t_warnings(sc, FINAL),
        "{{WARN_PAC}}": t_warnings(sc, PAC),
        "{{TER_FINAL}}": f"{sc[FINAL]['weighted_ter_pct']:.3f}",
        "{{TER_PAC}}": f"{sc[PAC]['weighted_ter_pct']:.3f}",
        "{{OVERLAP_FINAL}}": f"{sc[FINAL]['internal_exposure_overlap']:.3f}",
        "{{US_FINAL}}": f"{sc[FINAL]['modelled_geography']['country'].get('US', 0):.1f}",
        "{{CN_FINAL}}": f"{sc[FINAL]['modelled_geography']['country'].get('CN', 0):.1f}",
        "{{IT_FINAL}}": f"{sc[FINAL]['modelled_geography']['sector'].get('InformationTechnology', 0):.1f}",
        "{{IT_PAC}}": f"{sc[PAC]['modelled_geography']['sector'].get('InformationTechnology', 0):.1f}",
    }

    tpl = (REPORTS / "narrative_final_de.md").read_text()
    for k, v in tokens.items():
        tpl = tpl.replace(k, v)
    leftover = [t for t in tokens if t in tpl]
    unresolved = [w for w in tpl.split("{{")[1:] if "}}" in w]
    (OUTPUTS / "final_recommendation.md").write_text(tpl)
    print(f"final_recommendation.md written ({len(tpl)} chars)")
    if unresolved:
        print("WARNING unresolved tokens:", {u.split('}}')[0] for u in unresolved})


if __name__ == "__main__":
    main()
