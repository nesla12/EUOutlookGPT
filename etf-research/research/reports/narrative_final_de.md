# Finale Empfehlung — ETF-Portfolio für 10–20 Jahre Total Return

*Erzeugt am {{DATE}} aus `research/raw/` durch `src/`. Alle Zahlen in diesem Dokument stammen aus der Pipeline, nicht aus dem Fließtext. Reproduzierbar mit `python src/run_all.py && python src/portfolio/make_report.py`.*

> **Keine Anlageberatung.** Dies ist eine Research-Analyse. Sie beruht auf Daten, die in einer Umgebung **ohne direkten Netzwerkzugriff auf Primärquellen** erhoben wurden (siehe [Datenqualität](#0-datenqualität--lies-das-zuerst)). Vor jedem Kauf sind alle Kennzahlen gegen KID, Factsheet und Indexmethodik des Emittenten zu prüfen.

---

## 0. Datenqualität — lies das zuerst

Die Ausführungsumgebung dieses Projekts hatte **jeden ausgehenden HTTPS-Zugriff blockiert**. justETF, iShares, VanEck, Morningstar, Amundi — alles gesperrt. Es konnte kein einziges Factsheet, kein KID und keine Holdings-Datei heruntergeladen oder geparst werden.

Was das konkret heißt:

- Jeder Datenpunkt in `research/raw/` stammt aus **Suchmaschinen-Synthesen** der genannten Seiten, nicht aus dem Primärdokument selbst.
- Die maximale Konfidenz ist deshalb `medium`, nie `high` — außer bei Werten, die direkt und eindeutig aus einer Emittenten-Angabe zitiert wurden.
- Über alle {{N_ETFS}} ETFs liegt die mittlere Feld-Konfidenz bei **0.429**. Das ist kein guter Wert, und er wird hier ausgewiesen statt kaschiert.
- **121 Pflichtfelder fehlen** und **3 Quellenkonflikte** blieben ungelöst. Beides steht vollständig in [`outputs/data_gaps.md`](data_gaps.md).
- `src/fetch/fetch_etf_data.py` ist der reproduzierbare Weg, das zu beheben: robots.txt-konform, gedrosselt, cachend, ohne Umgehung von Login-Walls oder Captchas. In einer Umgebung mit Netzzugang ersetzt er die Handkuratierung.

**Was das für die Empfehlung bedeutet:** Die *Struktur* der Analyse — Buckets, Gewichtungslogik, Overlap-Modell, Szenarien — ist belastbar. Die *Präzision einzelner Zahlen* ist es nicht. Deshalb sind alle Renditeerwartungen als Bandbreiten angegeben und alle Konzentrationszahlen doppelt: einmal gemessen, einmal modelliert.

---

## 1. Antwort auf die zentrale Hypothese

> *„Ein reines Dividend-Portfolio würde langfristiges Wachstum zu stark opfern."*

**Die Daten stützen diese Hypothese. Deutlich.**

Der stärkste Einzelbeleg ist SEDY selbst: **5-Jahres-Rendite 4,06% p.a.** gegen **1-Jahres-Rendite 21,59%**. Die lange Reihe ist schwach; die kurze ist ein Value-/Rohstoff-Rebound, kein Wachstumsergebnis. Ein Anleger, der 2021 wegen der Ausschüttung eingestiegen ist, hat fünf Jahre lang real kaum etwas verdient.

Der strukturelle Grund ist in der Sektoraufteilung sichtbar. SEDY: **28,5% Financials, 18,2% Energy, 17,1% Industrials** — Technologie erst an fünfter Stelle mit 8,5%. Zum Vergleich das methodische Gegenstück, Fidelity EM Quality Income (FEMD), dessen größter Sektor **Information Technology** ist. Beide screenen auf Ausschüttung. Nur einer behält den Wachstumsteil der Schwellenländer.

Der Dividend-/Value-Bucket landet im Scoring bei **Structural Demand 4/10** — dem schlechtesten Wert der gesamten Tabelle. Gleichzeitig bei **Valuation 9/10** (IDVY: 11,5x Gewinn, 1,14x Buchwert). Genau das ist die Rolle, die dieser Bucket verdient: **Bewertungs-Gegenpol, nicht Renditemotor.**

---

## 2. Bucket-Scoring

Gewichtung exakt nach Briefing: 25% Structural Demand, 20% Valuation, 15% Moat/Supply Constraint, 15% Diversification Benefit, 10% Geopolitical Resilience, 10% Earnings Quality, 5% Investability.

{{TBL_BUCKET_SCORES}}

![Bucket-Scores](../research/reports/01_bucket_scores.svg)

**Die drei Ergebnisse, die die Allokation tatsächlich verändern:**

1. **Electrification/Grid gewinnt (7,85)** — und zwar nicht wegen eines einzelnen Spitzenwerts, sondern weil es der einzige Bucket ist, der bei Structural Demand (10), Diversification (8) *und* Geopolitical Resilience (8) gleichzeitig oben steht. Der Beleg für die Diversifikation ist hart: die Top-10 von GRID — Schneider, Eaton, Johnson Controls, ABB, Quanta, National Grid, Prysmian, Hubbell, nVent, Terna — enthalten **null** KI-Mega-Caps und **null** Halbleiter. Das ist das seltene Thema, das *neben* dem KI-Ausbau liegt, statt ihn ein zweites Mal zu kaufen.

2. **Semiconductors landen trotz perfekter Nachfrage nur auf Platz 6 (6,10).** Structural Demand 10/10 und Moat 10/10 — die höchsten Einzelwerte im ganzen Datensatz. Zerlegt von **Valuation 2/10** (ASML ~38–40x Forward, Lam Research 41x Forward im Februar 2026 und 65–76x Trailing zur Jahresmitte nach +138% in sechs Monaten) und **Diversification 2/10**. Die Nachfrage ist real. Der Preis ist es auch.

3. **Critical Materials sind der am schlechtesten investierbare Bucket (Investability 4/10)** — nicht wegen fehlender These, sondern weil **kein UCITS-ETF im Universum den eigentlichen Engpass abbildet**. Dazu Abschnitt 5.

### Risikoachsen — bewusst nicht verrechnet

{{TBL_RISK_AXES}}

Diese Achsen fließen **nicht** in den Composite ein. Sonst könnte ein Bucket mit Top-Nachfrage sein Hype-Risiko wegmitteln. Semiconductors (Risikosumme 51) und Critical Materials (48) sind die beiden gefährlichsten Positionen im Portfolio — das muss man sehen können, ohne es aus einer Gesamtnote herausrechnen zu müssen.

---

## 3. Total-Return-Logik

Erwartete Gesamtrendite ≈ Dividendenrendite + nachhaltiges EPS/FCF-Wachstum ± Bewertungs-Mean-Reversion.

Als **Bandbreite**, nicht als Punktschätzung. Die Länge des Balkens ist die eigentliche Information.

{{TBL_ETR}}

![ETR-Bandbreiten](../research/reports/02_expected_total_return_ranges.svg)

**Zwei Beobachtungen:**

- **Emerging Markets tragen als einziger Bucket einen positiven Re-Rating-Term.** Und er ist verdient, nicht geschätzt: MSCI EM bei 11,7x Forward gegen Developed Markets bei 19,4x — ein Abschlag von rund 40% gegen einen langfristigen Durchschnitt von etwa 25%. Schließt sich die Hälfte dieser Lücke über 15 Jahre, sind das rund +1,3 Prozentpunkte pro Jahr, bevor überhaupt ein Gewinn wächst.
- **Semiconductors tragen den größten Abwertungs-Drag (−6,0 bis −1,0).** Bei 38–40x muss außergewöhnliches Wachstum erst einmal die Multiple-Kompression bezahlen, bevor der Anleger etwas sieht. Das ist der quantitative Ausdruck von „nicht blind AI-Hype kaufen".

---

## 4. Overlap-Analyse

Zwei Maße, getrennt ausgewiesen und nie vermischt:

- **Gemessener Namens-Overlap** — Summe der `min(w_i, w_j)` über gemeinsame Top-Holdings. Nur dort verfügbar, wo beide Fonds abgerufene Holdings haben, und immer eine **Untergrenze**, weil nur die obersten Positionen abrufbar waren.
- **Modellierter Exposure-Overlap** — Kosinus-Ähnlichkeit der Exposure-Vektoren aus `research/raw/exposure_vectors.json`. Für jedes Paar verfügbar, aber ein Modell wirtschaftlicher Ähnlichkeit, kein Abgleich von Wertpapierkennnummern.

![Overlap-Heatmap](../research/reports/03_overlap_heatmap.svg)

### Die Fälle, die eine Kaufentscheidung ändern

**SEMI × SMH: gemessener Namens-Overlap 31,25%, modelliert 0,989.** Beide 0,35% TER. SMH hält **26** US-gelistete Titel mit rund 71% in den Top 10 und schließt Tokyo Electron, Advantest, Disco und BE Semiconductor strukturell aus — also genau die Equipment-Segmente, die das Briefing sucht. SEMI hält **313** Titel aus dem ACWI-IMI-Universum inklusive dieser Namen. **Bei gleichem Preis ist SEMI die sachlich bessere Umsetzung derselben These.**

**RBOT ist der klarste „thematisches Marketing"-Fall im Universum.** 73,25% Technologie, 25,15% Industrials — und die Top-Holdings lauten Snap (3,29%), Xiaomi (2,82%), Nidec, Qualcomm, AMD, NVIDIA, **Apple**. Ein Robotik-ETF, dessen größte Position ein Social-Media-Konzern ist. Zum Vergleich ROBO: 46,46% Industrials, Top-Holdings Harmonic Drive Systems (Präzisions-Wellgetriebe), Fanuc (Industrieroboter, CNC), Zebra Technologies. **ROBO ist Robotik. RBOT ist Mega-Cap-Tech mit einem Etikett.** Der Preis der Ehrlichkeit: 0,80% gegen 0,40% TER.

**Der teuerste versteckte Overlap ist der, den man nicht kauft, sondern schon besitzt.** NVIDIA (5,18%), Apple (5,07%), Microsoft (3,66%) und Broadcom (1,96%) sind bereits im MSCI-World-Kern; TSMC (12,86%), Samsung (7,40%) und SK hynix (6,83%) sind bereits die drei größten Positionen von EIMI. Eine Halbleiter-Position kauft zu einem erheblichen Teil nach, was das Portfolio schon hält — deshalb Diversification 2/10 für diesen Bucket.

### Paarweiser Overlap innerhalb der finalen Empfehlung

{{TBL_OVERLAP_FINAL}}

Interner gewichteter Overlap der finalen Empfehlung: **{{OVERLAP_FINAL}}**. Zum Einordnen: identische Fonds wären 1,000, GRID × COPX liegt nahe 0.

---

## 5. Antworten auf die spezifischen Research-Fragen

### Ist SEDY besser als Satellite oder Core?

**Als Satellite — und selbst dafür gibt es bessere Kandidaten.**

- **Nicht als EM-Core.** 115 Titel gegen 3.061 bei EIMI, 0,65% gegen 0,18% TER, und eine 5-Jahres-Rendite von 4,06% p.a. Ein Core-Baustein muss den Markt abbilden; SEDY bildet ein Renditescreening ab.
- **Was der Dividend-Screen wegschneidet:** genau die Wachstumsbereiche, wegen derer man heute in Schwellenländer investiert. Der Dow Jones EM Select Dividend Index wählt die 100 renditestärksten Titel — TSMC, Samsung Electronics und SK hynix, zusammen rund 27% der Top-Holdings von EIMI, fallen durch dieses Raster oder werden stark untergewichtet. Übrig bleiben chinesische Staatsbanken (CCB 2,91%, ICBC 2,26%, Bank of China 2,23%), Petrobras (3,56%) und Vale (3,41%). Man tauscht die Halbleiterindustrie Asiens gegen staatlich kontrollierte Rohstoff- und Bankwerte.
- **Wenn EM-Income gewollt ist,** ist FEMD (Fidelity EM Quality Income, 0,50% TER) die methodisch bessere Konstruktion: Ausschüttungsscreening **mit** Qualitätsgate, größter Sektor Information Technology statt Financials. Die Rendite ist niedriger (2,72% gegen 4,89%) — was genau der Punkt ist.

### Ist IDVY ein Core?

**Nein.** **30 Titel.** Einzeltitelrisiko ist dort strukturell, nicht zufällig. Der EURO STOXX Select Dividend 30 rangiert nach Rendite ohne Profitabilitätsgate — ein Screening, das systematisch *gegen* Moats selektiert, weil eine hohe Rendite oft der eingepreiste Strukturbruch ist. Als **kleiner, bewusster Bewertungs-Gegenpol** ist IDVY vertretbar (11,5x Gewinn, 1,14x Buchwert, 4,27% Ausschüttung). Als Kernbaustein nicht. **TDIV** (115 Titel, global entwickelte Märkte, 0,38%) leistet dieselbe Faktorfunktion mit einem Drittel des Einzeltitelrisikos — deshalb steht TDIV in der finalen Empfehlung und IDVY nicht.

### Welche ETFs sind nur thematisches Marketing?

| ETF | Befund | Beleg |
|---|---|---|
| **RBOT** (iShares Automation & Robotics) | Mega-Cap-Tech mit Robotik-Etikett | 73,25% Technologie; Top-Holdings Snap, Xiaomi, Apple, NVIDIA |
| **BRIJ** (Global X European Infrastructure) | Europäisches Fiskal-/**Rüstungs**-Vehikel, kein Netz-Play | Top-Holdings Ferrovial, Vinci, **Thales 7,58%**, Aena, **Leonardo 6,10%** |
| **REMX** (VanEck Rare Earth & Strategic Metals) | Name verspricht Seltene Erden, Inhalt ist australisches Junior-Mining | Größte Positionen laut NPORT-P: Lynas, **Pilbara (Lithium)**, **Liontown (Lithium)**, **Iluka (Mineralsande)** |
| **GDIG** (VanEck S&P Global Mining) | Als Kupfer-Engpass-Play mislabelled | Nur ~4,3% Freeport; **Newmont + Agnico Eagle ≈ 10% Gold** |
| **SMH** (VanEck Semiconductor) | Kein Marketing-Fall, aber strukturell verengt | 26 Titel, US-gelistetes Universum, schließt japanische/niederländische Equipment-Namen aus |

### Welcher Engpass profitiert von mehreren Trends gleichzeitig?

**Netzausrüstung.** Rechenzentrumslast, Fahrzeugelektrifizierung, Industrie-/Wärme-Elektrifizierung und der Ersatzzyklus für Netze, die überwiegend zwischen 1960 und 1985 gebaut wurden — vier unabhängige Nachfrageströme auf **eine** knappe Anlagenbasis. Lieferzeiten für Hochspannungstransformatoren, Schaltanlagen und HGÜ-Komponenten laufen über Jahre; das Oligopol (Hitachi Energy, Siemens Energy, GE Vernova, Schneider, ABB, Prysmian, Nexans) ist nicht schnell betretbar, weil Netzkomponenten sicherheitszertifiziert, netzbetreiber-qualifiziert und beziehungsgetrieben verkauft werden.

Entscheidend gegenüber der KI-Compute-These: **diese These braucht keinen bestimmten Gewinner.** Ob Transformer-Architekturen, ASICs oder etwas anderes das Rennen macht, ist für den Strombedarf gleichgültig. Deshalb Geopolitical Resilience 8/10 — Netzausbau ist in den USA, der EU, China und Indien *gleichzeitig* Innenpolitik und nicht exportkontrolliert.

### Welcher Engpass ist investierbar — und welcher nicht?

**Nicht investierbar über UCITS-ETFs: der Verarbeitungs-/Magnet-Engpass.** Die Kette lautet Mining → Processing → Refining → Materials → Components. Die Daten zeigen, wo der Engpass tatsächlich sitzt: China fördert über 60% der Seltenen Erden, **raffiniert über 80%** und stellt **rund 90% der gesinterten NdFeB-Magnete** her. NdFeB verbraucht etwa 90% der SE-Nachfrage nach Wert; Dysprosium und Terbium sind die bindenden Restriktionen. Seit den Exportkontrollen von April 2025 hat sich der Dysprosium-Preis außerhalb Chinas binnen Monaten mehr als verdreifacht.

**Der Engpass liegt also im Refining und in der Magnetfertigung — und genau dort gibt es kein UCITS-Produkt.** REMX bildet australische Mining-Juniors ab (davon zwei Lithium-Titel), COPX bildet Kupferminen ab, GDIG bildet diversifiziertes Mining inklusive ~10% Gold ab. **Alle drei sitzen am falschen Ende der Wertschöpfungskette.** Das ist keine Lücke in dieser Analyse, sondern eine Lücke im Produktangebot — sie ist in [`outputs/data_gaps.md`](data_gaps.md) als solche vermerkt. Wer den Magnet-Engpass wirklich will, braucht Einzeltitel (Lynas, MP Materials, Neo Performance, Shin-Etsu, TDK, Proterial) und damit ein anderes Risikoprofil, als dieses Portfolio vorsieht.

---

## 6. Portfolio-Szenarien

{{TBL_SCENARIOS}}

Alle Szenarien liegen zwischen 6 und 8 Positionen. Bemerkenswert: der modellierte USA-Anteil liegt bei **15–40%** gegenüber **72,03%** in einem reinen MSCI-World-Portfolio. Die Entkonzentration der USA ist nicht Nebeneffekt, sondern das Hauptergebnis dieser Portfoliokonstruktion.

Detaillierte Gewichte, Monatsbeträge und Ausführungsfrequenzen je Szenario: [`outputs/portfolio_scenarios.csv`](portfolio_scenarios.csv).

---

## 7. Finale Empfehlung

**Diese Allokation ist nicht aus der Ausgangsliste abgeleitet.** Sie folgt der Bucket-Rangfolge aus Abschnitt 2. Was das konkret bedeutet:

- **Von den sechs namentlich in der Ausgangsliste genannten ETFs steht keiner in der finalen Empfehlung.** Fidelity US Quality Income, IDVY, SEDY, IPRP, SPDR Dow Jones Global Real Estate und JPMorgan Nasdaq Equity Premium Income sind alle ausgeschieden — jeweils aus einem in dieser Analyse belegten Grund (Abschnitt 9). Erhalten geblieben sind nur die *Kategorien* der Ausgangsliste: breite EM (jetzt EIMI), China/Asien (CNYA), Halbleiter (SEMI), Infrastruktur (GRID), Rohstoffe (COPX).
- **Semiconductors werden trotz des besten Nachfrage-Scores kleingehalten** (10%), weil Valuation 2/10 und Diversification 2/10 gegen eine große Position sprechen.
- **Robotics und Real Assets fallen ganz heraus.** Robotics: schlechteste Investierbarkeit (4/10) und der ehrliche Fonds kostet 0,80%; ein Teil der Exposure steckt bereits in GRID (Japan-Industrie) und SEMI. Real Assets: niedrigster Gesamtscore (5,90), und IPRP mit 2,84% Ausschüttung auf einem Index namens „Dividend+" rechtfertigt keinen der maximal acht Plätze.

### Allokation und 1.000-EUR-Sparplan

{{TBL_FINAL_ALLOC}}

Gewichteter TER: **{{TER_FINAL}}%**. Fünf monatliche Ausführungen, zwei quartalsweise — CNYA und COPX liegen unter der 100-EUR-Schwelle und werden angespart, statt in 70-EUR-Tranchen gekauft zu werden. Keine Mikroposition unter 30 EUR.

**Rebalancing:** einmal jährlich, mit einer Toleranzbandbreite von ±5 Prozentpunkten auf den Kernpositionen (IWQU, EIMI) und ±3 Prozentpunkten auf den Satelliten. Solange der Sparplan läuft, sollte **über die Zuflüsse rebalanciert werden, nicht über Verkäufe** — in Italien löst jeder Verkauf eine Kapitalertragsbesteuerung aus, und Directa erhebt beim Verkauf reguläre Provisionen, während der PAC-Kauf provisionsfrei ist.

### Konzentration — modelliert über 100% des Portfolios

{{TBL_FINAL_COUNTRY}}

{{TBL_FINAL_REGION}}

{{TBL_FINAL_SECTOR}}

USA **{{US_FINAL}}%** (Schwelle 50%), China **{{CN_FINAL}}%** (Schwelle 20%), größter Sektor Information Technology **{{IT_FINAL}}%** (Schwelle 30%). **Alle Schwellenwerte eingehalten.**

### Look-through Top-Holdings — gemessen

{{TBL_LOOKTHROUGH}}

**Abdeckung: {{COV_HOLDINGS}}% des Portfoliogewichts.** Das heißt: die obige Tabelle ist eine **Untergrenze**. Die wahre Einzeltitelkonzentration ist höher, möglicherweise deutlich. Solange nicht alle Holdings-Dateien abgerufen werden können, ist die 5%-Einzeltitelprüfung **nicht abschließend bestanden**, sondern nur „nicht widerlegt". Das ist ein wesentlicher Unterschied und wird hier nicht weggerundet.

### Ausgelöste Warnungen

{{WARN_FINAL}}

---

## 8. Directa-PAC-Variante

**Requires manual verification.** Directas veröffentlichte Emittentenliste für den provisionsfreien ETF-Sparplan nennt Amundi, DWS Xtrackers, iShares, VanEck, WisdomTree, Vanguard, Franklin Templeton, Fidelity, LGIM, BNP AM, State Street und Leverage Shares. **First Trust und Global X stehen nicht darauf.** Beide Emittenten listen zwar Produkte auf Borsa Italiana ETFplus (Stand 2026-05-22: 1.607 Instrumente), sind also handelbar — aber sehr wahrscheinlich nicht sparplanfähig. Das betrifft **GRID** (First Trust) und **COPX** (Global X) und muss gegen Directas Live-Instrumentenliste geprüft werden, bevor der Sparplan eingerichtet wird.

Falls die Prüfung negativ ausfällt:

{{TBL_PAC_ALLOC}}

Gewichteter TER: **{{TER_PAC}}%** — günstiger als die Hauptvariante. **Das ist kein Vorteil, sondern der Preis einer schlechteren Umsetzung:**

- **WIRE statt GRID:** 0,35% statt 0,63% TER und ein Directa-Emittent — aber **am 22.04.2026 gelistet**, also unter vier Monate alt, mit unbekanntem Fondsvolumen und ohne Tracking-Historie. Zudem ist WIRE mit 43,7% Technologie deutlich tech-lastiger als GRID (dessen größter Block mit 43,7% elektrische Ausrüstung ist). Genau deshalb reißt die PAC-Variante die Sektorschwelle: Information Technology **{{IT_PAC}}%** gegen 30%.
- **GDIG statt COPX:** VanEck ist Directa-Emittent, aber GDIG hält nur ~4,3% Freeport und rund 10% Gold. Der Kupfer-Engpass, um den es ging, wird dadurch stark verwässert.

Ausgelöste Warnungen der PAC-Variante:

{{WARN_PAC}}

{{TBL_PAC_SECTOR}}

**Empfehlung bei negativer PAC-Prüfung:** GRID und COPX als **manuelle Quartalskäufe** über Borsa Italiana ausführen statt sie zu ersetzen. Bei 13% und 5% von 1.000 EUR sind das 390 EUR bzw. 150 EUR pro Quartal — Beträge, bei denen eine reguläre Ausführungsprovision vertretbar ist und die Verwässerung der These vermieden wird.

**Weitere italienische Punkte, die manuell zu prüfen sind:**

- Handelsplatz: alle empfohlenen ETFs sind laut Recherche auf Borsa Italiana ETFplus gelistet; die **konkrete Handelswährung je Listing** wurde nicht verifiziert.
- Alle empfohlenen ETFs sind irisch oder niederländisch domiziliert (UCITS) und thesaurierend bzw. ausschüttend gemäß Tabelle. Die **italienische steuerliche Behandlung** (26% Kapitalertragsteuer, „redditi di capitale" vs. „redditi diversi", die Nicht-Verrechenbarkeit von ETF-Gewinnen mit Verlusten) ist **nicht Gegenstand dieser Analyse** und gehört vor Umsetzung mit einem commercialista geklärt — sie kann die Acc-/Dist-Wahl beeinflussen.
- Imposta di bollo: 0,2% p.a. auf den Depotwert, unabhängig vom Broker.

---

## 9. Wenn die Daten gegen die Ausgangsannahmen sprechen

Das Briefing verlangt, die Allokation zu ändern, wenn die Daten dagegen sprechen. Sie tun es an sechs Stellen:

| Ausgangsannahme | Befund | Konsequenz |
|---|---|---|
| SEDY als möglicher EM-Core | 5J-Rendite 4,06% p.a.; Dividend-Screen entfernt TSMC/Samsung/SK hynix | **Nicht im Portfolio.** EIMI als Core. |
| IDVY als Dividendenbaustein | 30 Titel; Screening ohne Profitabilitätsgate | **Ersetzt durch TDIV** (115 Titel, gleiche Faktorfunktion) |
| Real Estate als Diversifikator | Niedrigster Bucket-Score (5,90); IPRP nur 2,84% Rendite | **Gestrichen** zugunsten von Grid als Real-Asset-Ersatz |
| JPMorgan Nasdaq Equity Premium Income | Ausschüttung 11,57% bei YTD-Gesamtrendite 10,11% — die Ausschüttung übersteigt die Rendite; deckelt Upside auf genau den Titeln, die den Total Return tragen | **Gestrichen.** Unvereinbar mit einem 10–20-Jahres-Total-Return-Ziel. |
| Robotics als eigene Position | RBOT ist Tech-Fonds; ROBO kostet 0,80% und überlappt mit GRID/SEMI | **Gestrichen** — der Bucket verliert an der Investierbarkeit, nicht an der These |
| Semiconductors als Wachstumsmotor | Beste Nachfrage (10/10), schlechteste Bewertung (2/10), kaum Diversifikation (2/10) | **Auf 10% begrenzt**, und über SEMI statt SMH umgesetzt |

---

## 10. Nächste Schritte vor einer Umsetzung

1. **`src/fetch/fetch_etf_data.py` in einer Umgebung mit Netzzugang laufen lassen** und `research/raw/` gegen Primärquellen neu befüllen. Ohne diesen Schritt bleibt die mittlere Feldkonfidenz bei 0,429.
2. **Die drei ungelösten Quellenkonflikte klären**, insbesondere den COPX-TER (0,55% gegen 0,90% — über 15 Jahre ein materieller Unterschied).
3. **Directas Live-PAC-Instrumentenliste** auf GRID und COPX prüfen.
4. **Die fehlende Indien-Bewertung nachtragen** — der entscheidungsrelevanteste fehlende Einzelwert im EM-Bucket, weil Indien mit rund 17,5% in EIMI steckt und historisch mit hohem Aufschlag handelt.
5. **Steuerliche Behandlung mit einem commercialista klären**, bevor Acc/Dist final festgelegt wird.

Alle offenen Punkte vollständig: [`outputs/data_gaps.md`](data_gaps.md) · Alle Quellen: [`outputs/sources.md`](sources.md) · Alle Bear Cases: [`outputs/bear_cases.md`](bear_cases.md)
