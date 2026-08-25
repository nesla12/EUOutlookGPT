"""Emit outputs/sources.md: the source registry plus a field-level index of
which source every datapoint in the universe came from."""
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from src.paths import SOURCES, NORMALIZED, OUTPUTS, RAW


def main():
    reg = json.load(open(SOURCES / "sources.json"))
    uni = json.load(open(NORMALIZED / "etf_universe.json"))["etfs"]

    usage = defaultdict(list)
    conf_by_src = defaultdict(lambda: defaultdict(int))
    for e in uni:
        for field, p in e["provenance"].items():
            s = p.get("source")
            if not s:
                continue
            usage[s].append(f"{e['id']}.{field}")
            conf_by_src[s][p.get("confidence", "unknown")] += 1

    L = ["# Quellenverzeichnis", "",
         "Erzeugt von `src/normalize/make_sources.py`. Jeder Datenpunkt in "
         "`research/raw/` referenziert eine Quellen-ID aus diesem Verzeichnis.", ""]

    sess = reg["retrieval_session"]
    L += ["## Erhebungskontext", "",
          f"- **Datum:** {sess['date']}",
          f"- **Kanal:** {sess['channel']}", "",
          f"> {sess['limitation']}", ""]

    L += ["## Quellenregister", "",
          "| ID | Quelle | Tier | URL | verwendete Felder | Konfidenzverteilung |",
          "|---|---|---|---|---|---|"]
    for sid in sorted(reg["sources"], key=lambda k: int(k[1:])):
        s = reg["sources"][sid]
        n = len(usage.get(sid, []))
        cd = ", ".join(f"{k}:{v}" for k, v in sorted(conf_by_src[sid].items())) or "—"
        L.append(f"| `{sid}` | {s['name']} | `{s['tier']}` | {s['url']} | {n} | {cd} |")
    L += ["", "`derived` bezeichnet Werte, die aus einem anderen Feld berechnet wurden "
              "(z. B. EUR aus USD). Sie sind keine berichteten Werte und stets `low`.", ""]

    L += ["## Tier-Definitionen", "",
          "| Tier | Bedeutung |", "|---|---|",
          "| `primary_regulatory` | Aufsichtsrechtliche Einreichung (SEC EDGAR NPORT-P) |",
          "| `primary_exchange` | Börsenmitteilung (Borsa Italiana ETFplus) |",
          "| `primary_broker` | Angaben des Brokers selbst (Directa) |",
          "| `primary_policy` | Behörde / internationale Organisation (IEA) |",
          "| `primary_industry` | Branchenverband mit eigener Erhebung (SEMI) |",
          "| `index_provider` | Indexanbieter (MSCI) |",
          "| `etf_issuer` | Emittent (iShares, VanEck, SPDR, Xtrackers, Fidelity, …) |",
          "| `secondary_research` | Research-Häuser (S&P Global, Adamas) |",
          "| `secondary_aggregator` | Datenaggregatoren (justETF, Morningstar, Cbonds, …) |",
          "| `secondary_press` | Fachpresse (ETF Stream, ETF Express) |",
          "| `estimate` | Eigene Schätzung — im Datensatz explizit markiert |", ""]

    L += ["## Modell-Inputs (keine erhobenen Daten)", "",
          "Zwei Dateien enthalten bewusst **Annahmen statt Messwerte**. Sie sind als Modell "
          "gekennzeichnet und werden in allen Ausgaben getrennt von gemessenen Daten geführt:", "",
          "| Datei | Zweck | Konfidenz |", "|---|---|---|",
          "| `research/raw/exposure_vectors.json` | Bildet jeden ETF auf gemeinsame Exposure-Faktoren ab, damit paarweiser Overlap berechenbar wird, obwohl vollständige Holdings-Dateien fehlen. | low–high je ETF, je Fonds ausgewiesen |",
          "| `research/raw/dimension_geography.json` | Bildet Exposure-Faktoren auf Länder- und Sektorgewichte ab, damit die Konzentrationstests über 100% des Portfolios laufen können. | low–medium |",
          "| `research/raw/bucket_assessments.json` | 0–10-Bewertungen je Bucket. Jede Teilnote trägt Begründung und Konfidenz. | je Teilnote ausgewiesen |", ""]

    L += ["## Vollständiger Feld-Index", "",
          "<details><summary>Welches Feld stammt aus welcher Quelle (aufklappen)</summary>", ""]
    for sid in sorted(usage, key=lambda k: (0 if k.startswith("S") else 1,
                                            int(k[1:]) if k.startswith("S") and k[1:].isdigit() else 0)):
        L.append(f"**`{sid}`** — {reg['sources'].get(sid, {}).get('name', sid)}")
        L.append("")
        L.append("`" + "`, `".join(sorted(usage[sid])) + "`")
        L.append("")
    L += ["</details>", ""]

    (OUTPUTS / "sources.md").write_text("\n".join(L))
    print(f"sources.md written ({sum(len(v) for v in usage.values())} attributed fields, "
          f"{len(usage)} distinct sources used)")


if __name__ == "__main__":
    main()
