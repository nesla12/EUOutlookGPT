"""Monthly implementation of a target allocation for a fixed EUR contribution.

Rules applied, per the brief:
  - avoid 20-30 EUR micro-positions
  - anything below ~100 EUR/month gets escalated to quarterly, merged, or dropped
  - round to tradeable amounts
"""
MICRO_EUR = 30.0
MIN_MONTHLY_EUR = 100.0


def plan(weights, monthly_eur=1000.0):
    rows = []
    for eid, w in weights:
        raw = monthly_eur * w / 100.0
        if raw < MICRO_EUR:
            freq, per_exec, action = "annual", round(raw * 12, -1), "MERGE_OR_DROP"
            note = (f"{raw:.0f} EUR/month is a micro-position. Merge into the nearest "
                    f"exposure or drop it - at this size the tracking noise exceeds the "
                    f"diversification benefit.")
        elif raw < MIN_MONTHLY_EUR:
            freq, per_exec, action = "quarterly", round(raw * 3, -1), "QUARTERLY"
            note = (f"{raw:.0f} EUR/month is below the 100 EUR guideline. Accumulate and "
                    f"buy quarterly at ~{round(raw*3,-1):.0f} EUR to keep spread cost per "
                    f"execution sensible.")
        else:
            freq, per_exec, action = "monthly", round(raw, -1), "MONTHLY"
            note = ""
        rows.append({
            "etf": eid, "weight_pct": round(w, 2),
            "eur_per_month_exact": round(raw, 2),
            "execution_frequency": freq,
            "eur_per_execution_rounded": per_exec,
            "action": action, "note": note,
        })
    return rows


def summarise(rows, monthly_eur=1000.0):
    monthly = sum(r["eur_per_execution_rounded"] for r in rows if r["execution_frequency"] == "monthly")
    quarterly = [r for r in rows if r["execution_frequency"] == "quarterly"]
    micro = [r for r in rows if r["action"] == "MERGE_OR_DROP"]
    return {
        "positions": len(rows),
        "monthly_executions": sum(1 for r in rows if r["execution_frequency"] == "monthly"),
        "eur_committed_monthly": monthly,
        "eur_parked_for_quarterly": round(sum(r["eur_per_month_exact"] for r in quarterly), 2),
        "quarterly_positions": [r["etf"] for r in quarterly],
        "micro_positions_flagged": [r["etf"] for r in micro],
        "residual_from_rounding_eur": round(monthly_eur - sum(r["eur_per_month_exact"] for r in rows), 2),
    }
