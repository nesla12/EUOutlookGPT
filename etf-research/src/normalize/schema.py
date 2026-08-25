"""Data model for the ETF universe.

Every numeric or categorical datapoint in research/raw/*.json is stored either as
a bare scalar or as a *provenance record*:

    {"v": <value>, "s": <source id>, "d": <retrieval date>,
     "dd": <data date>, "c": <confidence>, "note": <optional>}

The keys are short in the raw files to keep them hand-editable; this module
expands them into the full field names required by the brief.
"""

PROV_KEYS = {
    "v": "value",
    "s": "source",
    "d": "retrieval_date",
    "dd": "data_date",
    "c": "confidence",
    "note": "note",
}

# Confidence ladder. 'missing' is a first-class value: the brief forbids
# inventing data, so an absent number is recorded as absent and propagates
# into the gap report rather than being silently defaulted.
CONFIDENCE_ORDER = ["missing", "low", "medium", "high"]
CONFIDENCE_SCORE = {"missing": 0.0, "low": 0.34, "medium": 0.67, "high": 1.0}

# Source tiers, ordered from most to least authoritative.
TIER_ORDER = [
    "primary_regulatory",
    "primary_exchange",
    "primary_broker",
    "primary_policy",
    "primary_industry",
    "index_provider",
    "etf_issuer",
    "secondary_research",
    "secondary_aggregator",
    "secondary_press",
    "estimate",
]

# Fields that must be present for an ETF to be considered investable-grade in
# this analysis. Anything missing here is a blocking gap, not a nice-to-have.
CORE_FIELDS = ["ter", "aum", "dist_policy", "replication", "domicile", "index"]

# Fields required for the look-through overlap engine to say anything real.
LOOKTHROUGH_FIELDS = ["top_holdings", "country_weights", "sector_weights"]

SCALAR_FIELDS = [
    "ter", "aum_eur_m", "aum_usd_m", "dist_policy", "replication",
    "n_holdings", "inception",
]
STRUCT_FIELDS = ["country_weights", "sector_weights", "top_holdings"]


def unwrap(field):
    """Return (value, provenance_dict) for a raw field that may or may not be
    a provenance record. A bare scalar gets an 'unattributed' provenance."""
    if isinstance(field, dict) and "v" in field:
        prov = {PROV_KEYS[k]: v for k, v in field.items() if k in PROV_KEYS}
        prov.setdefault("confidence", "low")
        return field.get("v"), prov
    return field, {
        "value": field,
        "source": None,
        "retrieval_date": None,
        "data_date": None,
        "confidence": "low" if field is not None else "missing",
    }
