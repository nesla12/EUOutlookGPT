"""Execution layer: turn the target allocation into a concrete buying routine.

Replaces the earlier flat "under 100 EUR -> quarterly" heuristic. That rule was
built around per-order cost and has no basis on a commission-free savings plan.
The rule here is cost-driven instead:

  - PAC-eligible position   -> monthly, execution cost 0. Only real constraint
                               is Directa's rule that the rate must cover at
                               least one whole share.
  - not PAC-eligible        -> pick the frequency that minimises TOTAL cost,
                               which is the 5 EUR fee times the number of orders
                               PLUS the cash drag of money waiting to be invested.
                               Fee alone would say "buy once a year"; that is
                               wrong, because a year of uninvested contributions
                               costs several times the fee it saves.

Emits a 12-month calendar and an order-journal template.
"""
import csv
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import RAW, NORMALIZED, OUTPUTS

MONTHLY_BUDGET = 1000.0
FINAL = "5_final_recommendation"

# Issuers that appear on Directa's published commission-free savings-plan lists.
# Anything not on this list is treated as NOT PAC-eligible until verified - the
# conservative direction, because the cost consequence of being wrong is real.
PAC_ISSUER_KEYS = ["ishares", "blackrock", "vaneck", "xtrackers", "dws", "amundi",
                   "wisdomtree", "vanguard", "franklin", "fidelity", "lgim", "l&g",
                   "bnp", "state street", "spdr", "leverage shares", "graniteshares"]

FREQ = [("monatlich", 12), ("quartalsweise", 4), ("halbjaehrlich", 2), ("jaehrlich", 1)]
PAC_DAY = 15                     # chosen execution day inside the month
MANUAL_MONTHS = [1, 4, 7, 10]    # quarterly manual window, same day as the PAC

# Operational simplification: force every manual position onto the SAME quarterly
# session, even where the cost model prefers a different frequency. One routine
# beats two. The extra cost this causes is computed and reported, not hidden.
ALIGN_MANUAL_TO_QUARTERLY = True


def pac_eligible(provider):
    p = (provider or "").lower()
    return any(k in p for k in PAC_ISSUER_KEYS)


def order_fee(order_eur, bx):
    """Cheapest Directa commission profile for this order size.

    The 5 EUR flat profile only wins above ~2,630 EUR. Savings-plan top-up
    orders are far smaller than that, so the variable profile (0.19%, min 1.50,
    max 18) is the correct choice and is what this model uses.
    """
    flat = bx["manual_order"]["profile_simple_eur"]["v"]
    pct = bx["manual_order"]["profile_variable_pct"]["v"]
    var = min(18.0, max(1.5, order_eur * pct / 100.0))
    return (var, "variabel 0,19% (min 1,50 / max 18)") if var <= flat else (flat, "fisso 5 EUR")


def total_annual_cost(eur_per_month, n, fee, exp_return_pct):
    """Fee cost plus cash drag, per year, in EUR.

    With n purchases a year, contributions pile up for 12/n months before being
    invested. Average idle balance is therefore eur_per_month * (12/n) / 2, and
    the opportunity cost of that balance is the position's own expected return.
    """
    fees = fee * n
    avg_idle = eur_per_month * (12.0 / n) / 2.0
    drag = avg_idle * exp_return_pct / 100.0
    return fees + drag, fees, drag


def pick_frequency(eur_per_month, is_pac, bx, exp_return_pct):
    """PAC is always monthly and free. Otherwise minimise fee + cash drag, with
    the commission profile chosen per order size."""
    if is_pac:
        return "monatlich", 12, eur_per_month, 0.0, 0.0, 0.0, 0.0, "PAC (kostenfrei)"
    best = None
    for name, n in FREQ:
        order = eur_per_month * 12.0 / n
        fee, profile = order_fee(order, bx)
        total, fees, drag = total_annual_cost(eur_per_month, n, fee, exp_return_pct)
        if best is None or total < best[0]:
            best = (total, name, n, fees, drag, fee, profile)
    total, name, n, fees, drag, fee, profile = best
    order = eur_per_month * 12.0 / n
    return name, n, order, fee / order * 100.0, fees, drag, fee, profile


def main():
    uni = {e["id"]: e for e in json.load(open(NORMALIZED / "etf_universe.json"))["etfs"]}
    sc = json.load(open(NORMALIZED / "scenarios.json"))[FINAL]
    bx = json.load(open(RAW / "broker_execution.json"))

    bucket_scores = json.load(open(NORMALIZED / "bucket_scores.json"))
    etr_mid = {r["bucket"]: (r["etr_low_pct"] + r["etr_high_pct"]) / 2.0
               for r in bucket_scores["ranking"]}
    # Map each ETF to the expected return of the bucket it represents. Used ONLY
    # to price cash drag, never as a return forecast.
    ETF_BUCKET = {"IWQU": "global_quality_growth", "EIMI": "em_broad",
                  "GRID": "electrification_grid", "TDIV": "dividend_value",
                  "SEMI": "semiconductors", "CNYA": "china_asia_industrial",
                  "COPX": "critical_materials"}

    rows = []
    for eid, w in sc["weights"].items():
        e = uni[eid]
        eur = MONTHLY_BUDGET * w / 100.0
        is_pac = pac_eligible(e["provider"])
        exp_ret = etr_mid.get(ETF_BUCKET.get(eid, ""), 7.0)
        freq, n, order, cost_pct, fees, drag, fee, profile = pick_frequency(eur, is_pac, bx, exp_ret)
        align_penalty = 0.0
        if not is_pac and ALIGN_MANUAL_TO_QUARTERLY and n != 4:
            opt_total = fees + drag
            order = eur * 3.0
            fee, profile = order_fee(order, bx)
            q_total, q_fees, q_drag = total_annual_cost(eur, 4, fee, exp_ret)
            align_penalty = q_total - opt_total
            freq, n, fees, drag = "quartalsweise", 4, q_fees, q_drag
            cost_pct = fee / order * 100.0
        rows.append({
            "etf": eid, "name": e["name"], "isin": e["isin"], "ticker": e["ticker"],
            "provider": e["provider"], "ter_pct": e["ter"], "weight_pct": w,
            "eur_per_month": round(eur, 2),
            "pac_eligible_assumed": is_pac,
            "channel": "Directa PAC (automatisch)" if is_pac else "manuelle Order",
            "frequency": freq, "executions_per_year": n,
            "eur_per_order": round(order, 2),
            "execution_cost_eur_per_order": round(0.0 if is_pac else fee, 2),
            "commission_profile": profile,
            "execution_cost_pct_of_order": round(cost_pct, 3),
            "annual_execution_cost_eur": round(fees, 2),
            "assumed_expected_return_pct": round(exp_ret, 2),
            "annual_cash_drag_eur": round(drag, 2),
            "annual_total_friction_eur": round(fees + drag, 2),
            "alignment_penalty_eur_per_year": round(align_penalty, 2),
        })

    rows.sort(key=lambda r: (-r["eur_per_month"]))
    pac_rows = [r for r in rows if r["pac_eligible_assumed"]]
    man_rows = [r for r in rows if not r["pac_eligible_assumed"]]

    with open(OUTPUTS / "kaufplan_positionen.csv", "w", newline="") as fh:
        w_ = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w_.writeheader()
        w_.writerows(rows)

    # 12-month calendar starting next month.
    today = date.today()
    y, m = (today.year + (today.month // 12), today.month % 12 + 1)
    cal = []
    for i in range(12):
        mm = (m - 1 + i) % 12 + 1
        yy = y + (m - 1 + i) // 12
        for r in rows:
            if r["pac_eligible_assumed"]:
                cal.append({"jahr": yy, "monat": mm, "tag": PAC_DAY, "etf": r["etf"],
                            "isin": r["isin"], "betrag_eur": r["eur_per_order"],
                            "kanal": "PAC", "aktion": "automatisch - nichts zu tun"})
            elif mm in MANUAL_MONTHS and r["executions_per_year"] == 4:
                cal.append({"jahr": yy, "monat": mm, "tag": PAC_DAY, "etf": r["etf"],
                            "isin": r["isin"], "betrag_eur": r["eur_per_order"],
                            "kanal": "manuell", "aktion": "Limit-Order 15:30-17:00 CET"})
            elif r["executions_per_year"] == 2 and mm in (1, 7):
                cal.append({"jahr": yy, "monat": mm, "tag": PAC_DAY, "etf": r["etf"],
                            "isin": r["isin"], "betrag_eur": r["eur_per_order"],
                            "kanal": "manuell", "aktion": "Limit-Order 15:30-17:00 CET"})
            elif r["executions_per_year"] == 1 and mm == 1:
                cal.append({"jahr": yy, "monat": mm, "tag": PAC_DAY, "etf": r["etf"],
                            "isin": r["isin"], "betrag_eur": r["eur_per_order"],
                            "kanal": "manuell", "aktion": "Limit-Order 15:30-17:00 CET"})
    with open(OUTPUTS / "kaufplan_12monate.csv", "w", newline="") as fh:
        w_ = csv.DictWriter(fh, fieldnames=list(cal[0].keys()))
        w_.writeheader()
        w_.writerows(cal)

    # Order journal template.
    with open(OUTPUTS / "orderjournal_vorlage.csv", "w", newline="") as fh:
        w_ = csv.writer(fh)
        w_.writerow(["datum", "etf", "isin", "kanal", "soll_betrag_eur", "ist_betrag_eur",
                     "stueck", "kurs_eur", "spread_pct_geschaetzt", "gebuehr_eur",
                     "kumuliert_eingezahlt_eur", "notiz"])
        for r in rows:
            w_.writerow(["", r["etf"], r["isin"],
                         "PAC" if r["pac_eligible_assumed"] else "manuell",
                         r["eur_per_order"], "", "", "", "",
                         r["execution_cost_eur_per_order"], "", ""])

    summary = {
        "monthly_budget_eur": MONTHLY_BUDGET,
        "pac_positions": [r["etf"] for r in pac_rows],
        "manual_positions": [r["etf"] for r in man_rows],
        "eur_per_month_via_pac": round(sum(r["eur_per_month"] for r in pac_rows), 2),
        "eur_per_month_via_manual": round(sum(r["eur_per_month"] for r in man_rows), 2),
        "annual_execution_cost_eur": round(sum(r["annual_execution_cost_eur"] for r in rows), 2),
        "annual_execution_cost_pct_of_contributions": round(
            sum(r["annual_execution_cost_eur"] for r in rows) / (MONTHLY_BUDGET * 12) * 100, 3),
        "annual_cash_drag_eur": round(sum(r["annual_cash_drag_eur"] for r in rows), 2),
        "annual_total_friction_eur": round(sum(r["annual_total_friction_eur"] for r in rows), 2),
        "annual_total_friction_pct_of_contributions": round(
            sum(r["annual_total_friction_eur"] for r in rows) / (MONTHLY_BUDGET * 12) * 100, 3),
        "weighted_ter_pct": sc["weighted_ter_pct"],
        "imposta_di_bollo_pct": bx["holding_costs"]["imposta_di_bollo_pct"]["v"],
        "manual_sessions_per_year": len({n for r in man_rows for n in [r["executions_per_year"]]}) and
                                    max([r["executions_per_year"] for r in man_rows], default=0),
        "pac_execution_day": PAC_DAY,
    }
    # Variant A: GRID and COPX turn out to BE savings-plan eligible. Then the
    # whole thing is monthly, automatic and free. Computed so the two branches
    # can be compared before the user calls Directa.
    variant_all_pac = {
        "description": "Alle 7 Positionen sind PAC-faehig",
        "eur_per_month_via_pac": MONTHLY_BUDGET,
        "manual_sessions_per_year": 0,
        "annual_total_friction_eur": 0.0,
        "annual_total_friction_pct_of_contributions": 0.0,
        "positions": [{"etf": r["etf"], "frequency": "monatlich",
                       "eur_per_order": r["eur_per_month"], "channel": "Directa PAC"}
                      for r in rows],
    }
    summary["variant_A_all_pac"] = variant_all_pac
    summary["variant_B_penalty_vs_A_eur_per_year"] = summary["annual_total_friction_eur"]
    summary["alignment_penalty_total_eur_per_year"] = round(
        sum(r["alignment_penalty_eur_per_year"] for r in rows), 2)

    json.dump({"summary": summary, "positions": rows},
              open(NORMALIZED / "execution_plan.json", "w"), indent=2)

    print(f"{'ETF':<7}{'EUR/M':>8}{'Kanal':<28}{'Frequenz':<16}{'EUR/Order':>10}{'Kosten%':>9}")
    for r in rows:
        print(f"{r['etf']:<7}{r['eur_per_month']:>8.0f}{r['channel']:<28}{r['frequency']:<16}"
              f"{r['eur_per_order']:>10.0f}{r['execution_cost_pct_of_order']:>9.2f}")
    print(f"\nPAC: {summary['eur_per_month_via_pac']:.0f} EUR/Monat automatisch | "
          f"manuell: {summary['eur_per_month_via_manual']:.0f} EUR/Monat")
    print(f"\nAusrichtungs-Aufschlag (alles quartalsweise statt optimal): "
          f"{summary['alignment_penalty_total_eur_per_year']:.0f} EUR p.a.")
    print(f"Gebuehren p.a.: {summary['annual_execution_cost_eur']:.0f} EUR | "
          f"Cash-Drag p.a.: {summary['annual_cash_drag_eur']:.0f} EUR | "
          f"gesamt {summary['annual_total_friction_eur']:.0f} EUR "
          f"= {summary['annual_total_friction_pct_of_contributions']:.3f}% der Einzahlungen")
    return summary, rows


if __name__ == "__main__":
    main()
