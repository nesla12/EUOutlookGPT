"""Phase 5: four portfolio scenarios, each derived from the bucket ranking in
outputs/etf_scores.csv rather than from the starting allocation in the brief.

Each scenario is run through the look-through engine and the warning thresholds,
and through the 1,000 EUR/month savings-plan module.
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import OUTPUTS, NORMALIZED
from src.overlap.lookthrough import (load, portfolio_lookthrough, check_warnings,
                                    modelled_geography, check_modelled_warnings, cosine)
from src.portfolio.savings_plan import plan, summarise

SCENARIOS = {
    "1_balanced_total_return": {
        "label": "Balanced Total Return",
        "thesis": "Broad growth plus real diversification, with theme exposure sized so that "
                  "no single theme can decide the outcome. The default for a 10-20 year holder "
                  "who wants to stop thinking about it.",
        "weights": [("IWQU", 30), ("EIMI", 20), ("GRID", 12), ("TDIV", 12),
                    ("SEMI", 10), ("CNYA", 6), ("COPX", 5), ("IPRP", 5)],
    },
    "2_structural_growth": {
        "label": "Structural Growth",
        "thesis": "Overweights the four buckets with the highest structural-demand scores - "
                  "grid, semiconductors, China industrial, automation - and pays for it by "
                  "cutting the income and real-asset sleeves to zero.",
        "weights": [("IWQU", 26), ("EIMI", 16), ("GRID", 16), ("SEMI", 14),
                    ("CNYA", 12), ("ROBG", 8), ("COPX", 8)],
    },
    "3_contrarian_value_rotation": {
        "label": "Contrarian / Value Rotation",
        "thesis": "Leans on the two hardest valuation facts in the dataset - EM at a ~40% "
                  "discount to DM, and eurozone value at 11.5x earnings and 1.14x book - and "
                  "deliberately underweights the expensive US growth complex.",
        "weights": [("EIMI", 22), ("TDIV", 16), ("IDVY", 14), ("IPRP", 12),
                    ("GDIG", 10), ("CNYA", 10), ("IWQU", 8), ("COPX", 8)],
    },
    "6_codex_gpt56_balanced": {
        "label": "GPT-5.6 (Codex) Balanced Total Return",
        "thesis": "Independently produced from the same brief by GPT-5.6. A 45% ACWI IMI core, "
                  "15% EM overweight, and five small satellites. Reproduced here verbatim so the "
                  "two answers can be compared on the brief's own concentration tests rather than "
                  "on assertion - that model flagged its own USA and sector figures as "
                  "'requires manual verification' and could not compute them.",
        "weights": [("SPYI", 45), ("EIMI", 15), ("GRID", 12), ("ROBG", 8),
                    ("SMH_UCITS", 8), ("SPY2", 7), ("COPX", 5)],
    },
    "7_synthesis": {
        "label": "Synthese aus beiden Analysen",
        "thesis": "Concedes the core criticism (a sector-neutral quality screen adds mega-cap "
                  "overlap, not diversification, and owns no small caps), keeps the value "
                  "counterweight the other portfolio lacks and names as its own main weakness, "
                  "and swaps the concentrated 26-name semiconductor basket for the 313-name one "
                  "that actually reaches the equipment segment both analyses call the real moat.",
        "weights": [("SPYI", 40), ("EIMI", 14), ("GRID", 13), ("TDIV", 12),
                    ("SEMI", 9), ("ROBG", 7), ("COPX", 5)],
    },
    "5_final_recommendation": {
        "label": "FINAL RECOMMENDATION",
        "thesis": "Derived from the bucket ranking, not from the starting list. Keeps the two "
                  "highest-scoring buckets large (EM on valuation, grid on demand-plus-"
                  "diversification), sizes semiconductors DOWN despite the best demand score "
                  "because valuation and overlap both argue against it, and drops robotics and "
                  "real estate entirely rather than carry two sub-scale positions.",
        "weights": [("IWQU", 30), ("EIMI", 22), ("GRID", 13), ("TDIV", 13),
                    ("SEMI", 10), ("CNYA", 7), ("COPX", 5)],
    },
    "5b_final_directa_pac_variant": {
        "label": "FINAL RECOMMENDATION - Directa PAC variant",
        "thesis": "Identical thesis, but GRID (First Trust) and COPX (Global X) are replaced "
                  "because neither issuer appears on Directa's published commission-free savings-"
                  "plan issuer list. Both substitutes are worse expressions of the same idea and "
                  "the report says so explicitly.",
        "weights": [("IWQU", 30), ("EIMI", 22), ("WIRE", 13), ("TDIV", 13),
                    ("SEMI", 10), ("CNYA", 7), ("GDIG", 5)],
    },
    "4_barbell": {
        "label": "Barbell",
        "thesis": "A large cheap-and-broad base at one end, small high-conviction bottleneck "
                  "positions at the other, and nothing in the expensive middle. Fewest moving "
                  "parts of the four.",
        "weights": [("IWQU", 40), ("EIMI", 22), ("GRID", 12), ("TDIV", 12),
                    ("SEMI", 7), ("COPX", 7)],
    },
}


def weighted_ter(weights, uni):
    tot = cov = 0.0
    for eid, w in weights:
        ter = uni.get(eid, {}).get("ter")
        if ter is not None:
            tot += w * ter / 100.0
            cov += w
    return (round(tot, 4), round(cov, 1))


def internal_overlap(weights, vec):
    """Weight-weighted mean pairwise modelled overlap - how much the scenario
    duplicates itself."""
    dims, V = vec["dimensions"], vec["vectors"]
    num = den = 0.0
    for i, (a, wa) in enumerate(weights):
        for b, wb in weights[i + 1:]:
            if a in V and b in V:
                num += wa * wb * cosine(V[a], V[b], dims)
                den += wa * wb
    return round(num / den, 4) if den else None


def main():
    uni, vec, geo = load()
    rows, report = [], {}

    for key, sc in SCENARIOS.items():
        w = sc["weights"]
        lt = portfolio_lookthrough(w, uni)
        warns = check_warnings(lt, w, uni)
        mg = modelled_geography(w, vec, geo)
        mwarns = check_modelled_warnings(mg, w, uni)
        ter, ter_cov = weighted_ter(w, uni)
        pl = plan(w)
        summ = summarise(pl)
        ov = internal_overlap(w, vec)

        report[key] = {
            "label": sc["label"], "thesis": sc["thesis"],
            "weights": dict(w), "n_positions": len(w),
            "weighted_ter_pct": ter, "ter_coverage_pct": ter_cov,
            "internal_exposure_overlap": ov,
            "lookthrough": lt, "warnings": warns,
            "modelled_geography": mg, "modelled_warnings": mwarns,
            "savings_plan": pl, "savings_plan_summary": summ,
        }
        for eid, wt in w:
            pr = next(r for r in pl if r["etf"] == eid)
            rows.append({
                "scenario": key, "scenario_label": sc["label"], "etf": eid,
                "etf_name": uni.get(eid, {}).get("name", ""),
                "isin": uni.get(eid, {}).get("isin", ""),
                "weight_pct": wt, "ter_pct": uni.get(eid, {}).get("ter"),
                "eur_per_month": pr["eur_per_month_exact"],
                "execution_frequency": pr["execution_frequency"],
                "eur_per_execution": pr["eur_per_execution_rounded"],
                "action": pr["action"],
            })

    with open(OUTPUTS / "portfolio_scenarios.csv", "w", newline="") as fh:
        wtr = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        wtr.writeheader()
        wtr.writerows(rows)
    with open(NORMALIZED / "scenarios.json", "w") as fh:
        json.dump(report, fh, indent=2)

    for k, r in report.items():
        print(f"\n=== {r['label']} ({r['n_positions']} positions) ===")
        print(f"  weighted TER {r['weighted_ter_pct']}% (coverage {r['ter_coverage_pct']}% of weight)"
              f" | internal overlap {r['internal_exposure_overlap']}")
        c = r["lookthrough"]["coverage"]
        print(f"  look-through coverage: holdings {c['holdings_pct']}%, "
              f"country {c['country_pct']}%, sector {c['sector_pct']}%")
        s = r["savings_plan_summary"]
        print(f"  monthly executions {s['monthly_executions']}, quarterly {s['quarterly_positions']}, "
              f"micro {s['micro_positions_flagged']}")
        mg_ = r["modelled_geography"]
        print(f"  modelled: US {mg_['country'].get('US',0)}%  CN {mg_['country'].get('CN',0)}%  "
              f"top sector {list(mg_['sector'].items())[0]}")
        for wn in r["warnings"] + r["modelled_warnings"]:
            print(f"  [WARN] {wn}")
    return report


if __name__ == "__main__":
    main()
