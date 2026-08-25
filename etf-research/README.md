# ETF-Portfolio-Research — 10–20 Jahre Total Return

Reproduzierbare, datenbasierte Analyse für ein langfristiges UCITS-ETF-Portfolio mit **Total Return** als Zielgröße — nicht mit maximaler Dividendenrendite.

> **Keine Anlageberatung.** Research-Artefakt. Vor jeder Umsetzung sind alle Kennzahlen gegen KID, Factsheet und Indexmethodik des Emittenten zu prüfen.

---

## Kernergebnis in drei Sätzen

Die Bucket-Rangfolge fällt anders aus als die Ausgangsliste vermuten ließ: **Electrification/Grid (7,85) vor Emerging Markets (6,95)**, während Halbleiter trotz perfekter Nachfrage-Bewertung (10/10) wegen Valuation 2/10 und Diversification 2/10 nur auf Platz 6 landen. Der Dividend-Bucket erhält mit **Structural Demand 4/10** den schlechtesten Nachfragewert der Tabelle — die Hypothese des Auftrags, dass ein reines Dividendenportfolio Wachstum opfert, wird durch SEDYs realisierte **5-Jahres-Rendite von 4,06% p.a.** empirisch gestützt. Von den sechs namentlich in der Ausgangsliste genannten ETFs steht **keiner** in der finalen Empfehlung.

Vollständige Herleitung: [`outputs/final_recommendation.md`](outputs/final_recommendation.md)

---

## ⚠️ Datenrestriktion — vorab lesen

Die Umgebung, in der die Daten erhoben wurden, hatte **jeden ausgehenden HTTPS-Zugriff durch eine Egress-Policy blockiert**. justETF, iShares, VanEck, Morningstar, Amundi — alles gesperrt. Es konnte **kein einziges Factsheet, KID oder Holdings-File heruntergeladen oder geparst werden**.

Konsequenzen, die im gesamten Projekt konsequent durchgehalten sind:

| | |
|---|---|
| Erhebungskanal | Suchmaschinen-Synthese der Quellseiten, nicht das Primärdokument |
| Maximale Feldkonfidenz | `medium` (außer bei wörtlich zitierten Emittentenangaben) |
| Mittlere Feldkonfidenz über 37 ETFs | **0,429** |
| Fehlende Pflichtfelder | **121** |
| Ungelöste Quellenkonflikte | **3** |
| Look-through-Abdeckung der finalen Empfehlung | **58%** des Portfoliogewichts |

**Kein fehlender Wert wurde erfunden.** Fehlende Werte bleiben `null`, tragen `confidence: missing` und erscheinen in [`outputs/data_gaps.md`](outputs/data_gaps.md). Alle Konzentrationszahlen werden **doppelt** ausgewiesen — einmal gemessen (mit Abdeckungsgrad), einmal modelliert (über 100% des Portfolios).

[`src/fetch/fetch_etf_data.py`](src/fetch/fetch_etf_data.py) ist der reproduzierbare Weg, das zu beheben, sobald Netzzugang besteht.

---

## Schnellstart

```bash
cd etf-research
python src/run_all.py        # normalize -> score -> overlap -> scenarios -> charts -> sources -> report
```

Keine Abhängigkeiten. Reines Python ≥3.9, Standardbibliothek. Charts werden als handgebautes SVG erzeugt, damit die Pipeline auf einer nackten Python-Installation läuft und die Ausgabe im Git-Diff lesbar bleibt.

Einzelne Stufen:

```bash
python src/normalize/normalize.py      # Rohdaten -> normalisiertes Universum + Lückenreport
python src/scoring/score.py            # Bucket-Scores + Total-Return-Bandbreiten
python src/overlap/lookthrough.py      # Overlap-Matrix + Look-through
python src/portfolio/scenarios.py      # 6 Szenarien + 1.000-EUR-Sparplan
python src/charts/make_charts.py       # SVG-Grafiken
python src/portfolio/make_report.py    # finale Empfehlung zusammensetzen
```

Daten neu erheben (nur mit Netzzugang):

```bash
python src/fetch/fetch_etf_data.py --all --delay 3
```

---

## Verzeichnisstruktur

```
etf-research/
├── research/
│   ├── raw/                        handkuratierte Rohdaten, jedes Feld mit Provenienz
│   │   ├── core_quality.json           Bucket 1  — Global/DM Quality Growth   (8 ETFs)
│   │   ├── emerging_markets.json       Bucket 2  — EM broad/factor/income     (7 ETFs)
│   │   ├── china_asia.json             Bucket 3  — China/Asien industriell    (3 ETFs)
│   │   ├── thematic.json               Bucket 4-7 — Semis/Robotik/Grid/Materials (11 ETFs)
│   │   ├── income_realassets.json      Bucket 8-9 — Dividende/Value + Real Assets (8 ETFs)
│   │   ├── macro_facts.json            Bewertungsniveaus, Angebotsdaten, Broker-Fakten
│   │   ├── bucket_assessments.json     0-10-Bewertungen mit Begründung je Teilnote  [JUDGEMENT]
│   │   ├── exposure_vectors.json       ETF -> Exposure-Faktoren                     [MODELL]
│   │   └── dimension_geography.json    Faktoren -> Land/Sektor                      [MODELL]
│   ├── normalized/                 generiert: flaches Universum, Scores, Overlap, Szenarien
│   ├── sources/sources.json        Quellenregister mit Tier-Klassifikation
│   └── reports/                    generiert: SVG-Grafiken + Narrativ-Template
├── src/
│   ├── fetch/                      robots.txt-konformer, gedrosselter, cachender Fetcher
│   ├── normalize/                  Schema, Normalisierung, Datenqualität, Quellenindex
│   ├── scoring/                    gewichtetes Bucket-Scoring + Total-Return-Zerlegung
│   ├── overlap/                    Look-through + Overlap-Matrix + Warnschwellen
│   ├── portfolio/                  Szenarien, Ausfuehrungsplan, Report-Assembler
│   ├── charts/                     abhängigkeitsfreie SVG-Ausgabe
│   └── run_all.py                  Gesamtpipeline
└── outputs/
    ├── etf_universe.csv            37 ETFs mit Datenqualitätsmetriken
    ├── etf_scores.csv              9 Buckets, 7 Teilnoten, 7 Risikoachsen, ETR-Bandbreiten
    ├── overlap_matrix.csv          27×27 Exposure-Overlap
    ├── portfolio_scenarios.csv     6 Szenarien × Positionen × Sparplan
    ├── final_recommendation.md     ← Analyse: warum diese Allokation
    ├── kaufplan.md                 ← Ausfuehrung: was, wo, wann kaufen
    ├── kaufroutine.html            ← dieselbe Routine als Artifact-Seite
    ├── kaufplan_positionen.csv     Kanal/Frequenz/Gebuehr je Position
    ├── kaufplan_12monate.csv       12-Monats-Kalender
    ├── orderjournal_vorlage.csv    Tracking-Vorlage
    ├── bear_cases.md               Red Team, 5 Fragen je Position
    ├── data_gaps.md                fehlende Felder, Konflikte, Verifikationspunkte
    └── sources.md                  Quellenverzeichnis + Feld-Index
```

---

## Methodik

### 1. Datenmodell und Provenienz

Jeder Datenpunkt in `research/raw/` ist entweder ein nackter Skalar oder ein **Provenienz-Record**:

```json
"ter": {"v": 0.35, "s": "S1", "d": "2026-08-25", "dd": "2026-08", "c": "medium"}
```

`v` Wert · `s` Quellen-ID · `d` Abrufdatum · `dd` Datenstand · `c` Konfidenz · `note` optional.

Konfidenzleiter: `missing` → `low` → `medium` → `high`. **`missing` ist ein vollwertiger Wert**, kein Platzhalter — er propagiert in den Lückenreport, statt still auf einen Default zu fallen.

Quellen-Tiers (absteigend): `primary_regulatory`, `primary_exchange`, `primary_broker`, `primary_policy`, `primary_industry`, `index_provider`, `etf_issuer`, `secondary_research`, `secondary_aggregator`, `secondary_press`, `estimate`.

### 2. Bucket-Scoring

Gewichtung exakt nach Auftrag: Structural Demand 25% · Valuation 20% · Moat/Supply Constraint 15% · Diversification Benefit 15% · Geopolitical Resilience 10% · Earnings Quality 10% · Investability 5%.

Jede Teilnote trägt Begründung **und** Konfidenz. Daraus entsteht neben dem Score eine **Evidenz-Konfidenz** — ein Bucket kann gut abschneiden und gleichzeitig schwach belegt sein, und beides ist sichtbar.

Sieben Risikoachsen (Hype, Drawdown, Zyklizität, China-Abhängigkeit, US-Mega-Cap-Abhängigkeit, Rohstoffabhängigkeit, Zinssensitivität) werden **separat** ausgewiesen und **nicht** in den Composite verrechnet — sonst könnte ein Bucket sein Hype-Risiko wegmitteln.

### 3. Total-Return-Zerlegung

```
Erwartete Gesamtrendite ≈ Dividendenrendite
                        + nachhaltiges EPS/FCF-Wachstum
                        ± Bewertungs-Mean-Reversion
```

Ergebnis ist immer eine **Bandbreite**. Die Breite ist selbst Information: ein breiter Balken heißt „wir wissen es nicht genau", und das wird so ausgegeben statt in einen Mittelwert gerundet.

### 4. Overlap — zwei getrennte Maße

| Maß | Verfügbarkeit | Aussage |
|---|---|---|
| **Gemessener Namens-Overlap** | nur wo beide Fonds Holdings haben | `Σ min(w_i, w_j)` über gemeinsame Titel. **Untergrenze** — nur Top-Positionen waren abrufbar |
| **Modellierter Exposure-Overlap** | jedes Paar | Kosinus-Ähnlichkeit der Exposure-Vektoren. Modell wirtschaftlicher Ähnlichkeit, kein Abgleich von Wertpapieren |

Beide werden **nebeneinander** ausgewiesen und nie zu einer Zahl verschmolzen.

### 5. Konzentration und Warnschwellen

Einzelunternehmen >5% · Land >40% · Sektor >30% · USA >50% · China >20% · Immobilien >15%.

Analyse-Warnschwellen, keine Portfolioregeln. Sie laufen gegen die **modellierte** Geografie, die 100% des Portfolios abdeckt; die gemessene Variante wird zusätzlich mit ihrem Abdeckungsgrad ausgewiesen. Liegt die Abdeckung unter 60%, gibt die Engine das explizit als eigene Warnung aus — eine Prüfung auf unvollständigen Daten ist „nicht widerlegt", nicht „bestanden".

### 6. Ausfuehrungslogik

Die urspruengliche Heuristik ("unter 100 EUR → quartalsweise") war auf Ordergebuehren ausgelegt und hat
beim **kostenlosen** Directa-PAC keine Grundlage. `src/portfolio/execution_plan.py` ersetzt sie durch ein
Gesamtkostenmodell:

- **PAC-faehige Position** → monatlich, Ausfuehrungskosten 0. Einzige echte Restriktion ist Directas Regel,
  dass die Rate mindestens einen ganzen Anteil abdecken muss.
- **Nicht PAC-faehig** → die Frequenz, die *Gebuehren + Cash-Drag* minimiert. Gebuehren allein wuerden
  "einmal im Jahr kaufen" sagen; das ist falsch, weil ein Jahr uninvestierter Einzahlungen ein Vielfaches
  der eingesparten Gebuehr kostet. Cash-Drag wird mit der ETR-Mitte des jeweiligen Buckets bepreist.
- **Provisionsprofil je Ordergroesse.** Directas variables Profil (0,19 %, min 1,50 / max 18 EUR) schlaegt
  die 5-EUR-Flat unterhalb von ~2.630 EUR — bei den hier anfallenden Ordergroessen also immer.
- **Operative Vereinfachung:** alle manuellen Positionen laufen auf *derselben* Quartals-Session, auch wo
  das Modell eine andere Frequenz vorzieht. Der Aufpreis dafuer wird berechnet und ausgewiesen (1 EUR/Jahr),
  nicht verschwiegen.

---

## Vorgehen (Phasen)

| Phase | Inhalt | Artefakt |
|---|---|---|
| 1 | Universum (37 UCITS-ETFs, 9 Buckets) und Datenmodell definiert | `src/normalize/schema.py` |
| 2 | Daten erhoben, jedes Feld mit Quelle/Datum/Konfidenz | `research/raw/*.json` |
| 3 | Normalisiert, Datenqualität geprüft, Lücken dokumentiert | `outputs/data_gaps.md` |
| 4 | Bucket-Scores, Risikoachsen, Overlap, Look-through | `outputs/etf_scores.csv`, `outputs/overlap_matrix.csv` |
| 5 | 4 Szenarien + finale Empfehlung + Directa-PAC-Variante | `outputs/portfolio_scenarios.csv` |
| 6 | Red Team: 5 Fragen je Position | `outputs/bear_cases.md` |
| 7 | Synthese aus der Analyse, nicht aus der Ausgangsliste | `outputs/final_recommendation.md` |
| 8 | Ausfuehrungssystem: Kanal, Frequenz, Order-Regeln, Kalender | `outputs/kaufplan.md` |

---

## Scraping-Ethik

`src/fetch/fetch_etf_data.py` erzwingt im Code:

- `robots.txt` wird je Host geladen und respektiert; ist sie nicht erreichbar, wird **nicht** abgerufen
- feste Verzögerung zwischen Requests, ein Request pro Host gleichzeitig
- **keine** Umgehung von Login-Walls, Captchas oder Session-Cookies; 401/403 führt zum Abbruch mit Hinweis, nicht zu einem Workaround
- lokaler Response-Cache, damit ein Re-Run die Quelle nicht erneut belastet
- identifizierender User-Agent
- Parsing bewusst nicht generisch implementiert: ein stillschweigend falscher Parse ist schlechter als kein Parse

---

## Bekannte Schwächen

1. **Datenqualität ist die größte Schwäche des Projekts** — mittlere Feldkonfidenz 0,429. Erste Maßnahme vor jeder Umsetzung: Fetcher mit Netzzugang laufen lassen.
2. **Look-through-Abdeckung 58%** — die Einzeltitel-Konzentrationsprüfung ist damit nicht abschließend.
3. **Die modellierte Geografie ist ein Modell**, keine Messung. Sie macht die Konzentrationsfragen beantwortbar, ersetzt aber keine Holdings-Analyse.
4. **Drei ungelöste Quellenkonflikte**, darunter der COPX-TER (0,55% vs. 0,90%).
5. **Kein UCITS-ETF im Universum bildet den Verarbeitungs-/Magnet-Engpass ab** — eine Lücke im Produktangebot, nicht in der Analyse.
6. **Directa-Sparplanfähigkeit für First Trust und Global X ist nicht verifiziert** und mit `requires manual verification` markiert.
7. **Italienische Steuerbehandlung ist nicht Gegenstand dieser Analyse** und kann die Acc-/Dist-Wahl beeinflussen.

---

## Verhältnis zum übrigen Repository

Dieses Verzeichnis ist eigenständig und hat keinerlei Bezug zum C#-Outlook-Add-in im Wurzelverzeichnis. Es liegt als abgeschlossener Unterbaum unter `etf-research/`, damit die vom Auftrag geforderte Struktur (`research/`, `src/`, `outputs/`) nicht mit dem bestehenden Projekt kollidiert.
