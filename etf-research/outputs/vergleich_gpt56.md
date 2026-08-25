# Quervergleich: GPT-5.6 (Codex) gegen diese Analyse

Zwei unabhängige Antworten auf denselben Auftrag, gleicher Datenstichtag (25.08.2026).
Die fremde Antwort liegt vollständig in `research/sources/external_gpt56_final_recommendation.md`.

Beide Portfolios wurden durch **dieselbe** Engine gerechnet (`src/overlap/lookthrough.py`,
`src/portfolio/scenarios.py`) — die Zahlen unten sind reproduzierbar, nicht behauptet.

---

## 1. Wo beide unabhängig übereinstimmen

Das ist der belastbarste Teil des Vergleichs: zwei Modelle, getrennte Recherche, gleiches Ergebnis.

| Befund | GPT-5.6 | Diese Analyse |
|---|---|---|
| **Grid/Elektrifizierung ist der stärkste strukturelle Satellit** | 12 % GRID | 13 % GRID, höchster Bucket-Score 7,85 |
| **EIMI als EM-Core, nicht SEDY** | ja | ja |
| **SEDY ist höchstens Satellite** | ja | ja |
| **IDVY ist kein Europa-Core** | 30 Titel, ~53 % Financials | 30 Titel, kein Profitabilitätsgate |
| **Rare-Earth-ETFs bilden Mining ab, nicht den Processing-/Magnet-Engpass** | ja | ja |
| **Halbleiter klein halten trotz starker Nachfrage** | 8 % | 10 % |
| **COPX 5 %** | ja | ja |
| **Kein reines Dividendenportfolio** | ja | ja |

Die Kernhypothese des Auftrags gilt damit als doppelt bestätigt.

---

## 2. Berechneter Vergleich

| Metrik | GPT-5.6 Balanced | Diese Empfehlung | Synthese |
|---|---:|---:|---:|
| Positionen | 7 | 7 | 7 |
| gewichteter TER | **0,299 %** | 0,336 % | 0,336 % |
| USA (modelliert) | **42,9 %** | **35,7 %** | 38,9 % |
| China (modelliert) | 4,6 % | 11,4 % | 4,3 % |
| größter Sektor (IT) | 29,1 % | 28,5 % | 28,6 % |
| interner Exposure-Overlap | 0,109 | 0,121 | 0,180 |
| **Schwellen-Überschreitungen** | **1** | **0** | **0** |

**Die eine Überschreitung:** GPT-5.6 markiert im eigenen Bericht „Land >40 %: USA wahrscheinlich ja;
vollständige Country-Datei erforderlich" und „USA >50 %: wahrscheinlich knapp unter/um die Schwelle;
manuell verifizieren". Diese Engine kann es rechnen: **USA 42,9 %.** Die USA-spezifische 50-%-Schwelle
wird eingehalten, die generische 40-%-Länderschwelle **nicht**. Die Selbsteinschätzung war richtig —
und sie fällt gegen das eigene Portfolio aus.

Ursache: ein 45-%-Block in ACWI IMI (~63–65 % USA) mit nur 15 % EM darüber ergibt mehr USA als
30 % Developed-Quality plus 22 % EM. Der „breitere" Core ist auf Portfolioebene der konzentriertere.

---

## 3. Wo GPT-5.6 recht hat und diese Analyse nachgibt

**① Der Quality-Core diversifiziert nicht.** Zitat: *„Ein zusätzlicher Quality-ETF erhöht vor allem
die Überschneidung mit US-Mega-Caps; er diversifiziert weniger, als das Label suggeriert."*

Das deckt sich mit den eigenen Zahlen dieser Analyse: `global_quality_growth` bekam
**Diversification 3/10**, und MSCI Sector Neutral Quality bildet die Sektorgewichte des Mutterindex
per Konstruktion nach — reduziert die Tech-Konzentration also gerade nicht. Dazu: IWQU enthält
**keine Small Caps**, SPYI schon, bei 0,17 % statt 0,25 % TER. Der Einwand ist berechtigt.

**② Kein separates China-Exposure.** Die Begründung — Überkapazität und Preiskrieg können reale
industrielle Stärke in schlechte Aktionärsrenditen übersetzen — ist identisch mit dem Bear Case
dieser Analyse für CNYA. Und die eigenen Scores stützen die Vorsicht: **Earnings Quality 3/10,
Geopolitical Resilience 2/10** (beides die schlechtesten Werte der Tabelle), plus **Valuation 8/10
mit `confidence: low`**, weil kein aktuelles A-Aktien-KGV erhoben werden konnte. Die 7-%-Position
lag vor ihrer Evidenz. **Sie fällt in der Synthese weg.**

**③ Zwei Fakten, die hier fehlten:** IDVY mit **~53 % Financials** (hier lag nur die Reihenfolge vor,
keine Gewichte) und **Xetra bei Directa ab 9,50 € pro Order** — was die Empfehlung, auf Borsa Italiana
zu handeln, zusätzlich stützt.

---

## 4. Wo diese Analyse besser liegt

**① Falsches Halbleiter-Vehikel.** GPT-5.6 diagnostiziert das Problem exakt: *„Der attraktivste Moat
liegt häufig in Lithografie, Deposition, Etching, Metrology, EDA und Advanced Packaging. Der verfügbare
UCITS-Korb vermischt diese mit bereits hoch bewerteten Compute-Gewinnern."* — und kauft dann trotzdem
VVSM: **26 Titel, US-gelistetes Universum**, das Tokyo Electron, Advantest, Disco und BE Semiconductor
strukturell ausschließt. Also genau die Equipment-Namen, die im selben Absatz als der eigentliche Moat
benannt werden.

**iShares SEMI (`IE000I8KRLL9`)** kostet denselben TER von 0,35 %, hält **313 Titel** aus dem
ACWI-IMI-Universum und erreicht diese Segmente. Gemessener Namens-Overlap der beiden: 31,25 %.
Das Vehikel scheint im 19-ETF-Universum der Gegenanalyse nicht enthalten gewesen zu sein.

**② Kein Value-Gegenpol.** GPT-5.6 nennt als Hauptproblem des eigenen Balanced-Portfolios
*„Capex- und Semiconductor-Cluster"* — und hält dann GRID + ROBO + VVSM + COPX = **33 % am selben
globalen Investitionszyklus**, dazu einen wachstumslastigen Core. Als Absicherung wird die
45-%-Core-Position benannt. ACWI IMI ist aber keine Absicherung gegen einen Capex- und
Multiple-Rückgang, sondern fällt mit. Die 12–13 % TDIV dieser Analyse (11,5x Gewinn, 1,14x Buchwert
im vergleichbaren IDVY) sind die direkte Antwort auf die selbst benannte Schwäche.

**③ Der Ausführungsplan kostet unnötig Geld.** Das ist der konkreteste Punkt. GPT-5.6 stellt vier
Positionen auf Quartalskäufe und eine auf monatliche Handkäufe, ohne die Emittenten gegen Directas
PAC-Liste zu prüfen:

| ETF | Emittent | GPT-5.6 | PAC-fähiger Emittent? | Gebühr/Jahr |
|---|---|---|---|---:|
| SPYI | State Street | monatlich | ja | 0 € |
| EIMI | iShares | monatlich | ja | 0 € |
| **GRID** | **First Trust** | **monatlich** | **nein** → 12 Handorders | **18 €** |
| **ROBG** | **L&G (LGIM)** | **quartalsweise** | **ja** → könnte gratis monatlich | **6 €** |
| **SMH_UCITS** | **VanEck** | **quartalsweise** | **ja** → könnte gratis monatlich | **6 €** |
| **SPY2** | **State Street** | **quartalsweise** | **ja** → könnte gratis monatlich | **6 €** |
| COPX | Global X | quartalsweise | nein | 6 € |
| | | | **Summe** | **42 €** |

Drei Positionen werden quartalsweise gekauft, obwohl ihre Emittenten auf Directas veröffentlichter
PAC-Liste stehen und sie monatlich kostenlos laufen könnten. Umgekehrt wird ausgerechnet die eine
Position ohne PAC-Emittenten auf monatlich gestellt — 12 Handorders im Jahr.

**42 € statt 12 € Gebühren, 28 statt 8 Handorders pro Jahr.** Beides vermeidbar.

**④ Konzentration berechenbar statt geschätzt.** Vier der sieben Warnschwellen bleiben in der
Gegenanalyse bei „wahrscheinlich" oder „neu berechnen". Diese Pipeline rechnet sie über 100 % des
Portfolios (modelliert, klar als Modell gekennzeichnet) und trennt gemessene von modellierten Werten.

---

## 5. Synthese

| ISIN | ETF | Gewicht | Herkunft der Entscheidung |
|---|---|---:|---|
| `IE00B3YLTY66` | State Street SPDR MSCI ACWI IMI | **40 %** | GPT-5.6 — Quality-Tilt aufgegeben, Small Caps gewonnen |
| `IE00BKM4GZ66` | iShares Core MSCI EM IMI | **14 %** | beide |
| `IE000J80JTL1` | First Trust Smart Grid Infrastructure | **13 %** | beide |
| `NL0011683594` | VanEck DM Dividend Leaders | **12 %** | diese Analyse — der fehlende Gegenpol |
| `IE000I8KRLL9` | iShares MSCI Global Semiconductors | **9 %** | diese Analyse — besseres Vehikel als VVSM |
| `IE00BMW3QX54` | L&G ROBO Global Robotics | **7 %** | GPT-5.6 — echte Robotik, PAC-fähig |
| `IE0003Z9E2Y3` | Global X Copper Miners | **5 %** | beide |

USA 38,9 % · China 4,3 % · IT 28,6 % · TER 0,336 % · **keine Schwellenüberschreitung**.

**Der ehrliche Preis:** der interne Overlap steigt auf 0,180 (gegen 0,121 und 0,109), weil SPYI
bereits ~10 % EM enthält und EIMI darauf noch einmal EM legt. Ein breiter Core und ein EM-Overweight
zählen zwangsläufig doppelt. Das ist der bewusst gezahlte Preis für Small Caps und 8 Basispunkte
weniger TER.

**Offene Entscheidung:** ob 5 % CNYA aus dem SPYI-Block herausgeschnitten werden. Diese Analyse
bewertet den Bucket mit 6,50 (Rang 3 von 9), die Gegenanalyse empfiehlt null. Die Evidenz für die
Bewertungsnote ist hier die schwächste der gesamten Tabelle — deshalb steht die Position in der
Synthese nicht drin und muss bewusst hinzugefügt werden, nicht bewusst gestrichen.
