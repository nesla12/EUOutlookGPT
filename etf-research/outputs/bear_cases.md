# Red Team — Bear Case je Position der finalen Empfehlung

Für jede der sieben Positionen: Warum die These falsch sein könnte, welche technologische Substitution droht, welche geopolitische Entwicklung schadet, welche Bewertungsannahme zu optimistisch ist, und welche Alternative denselben Trend besser abbilden könnte.

Grundlagen in `research/raw/`, Scoring in `outputs/etf_scores.csv`, Datenlücken in `outputs/data_gaps.md`.

---

## 1. IWQU — iShares Edge MSCI World Quality Factor (30%) · `IE00BP3QZ601`

**1. Warum die These falsch sein könnte.**
Der Quality-Faktor hat in den letzten fünfzehn Jahren überwiegend deshalb funktioniert, weil er strukturell in US-Mega-Cap-Tech übergewichtet war — also weil er ein verstecktes Momentum-Exposure trug. Fällt dieses Segment, fällt Quality mit, und der Anleger entdeckt, dass er kein defensives Faktor-Exposure gekauft hat, sondern dasselbe Risiko mit einem beruhigenden Namen. Hinzu kommt: „Sector Neutral" bedeutet, dass der Index die Sektorgewichte des MSCI World *nachbildet*. Er reduziert also gerade **nicht** die Technologie-Konzentration — er wählt nur innerhalb jedes Sektors die profitableren Titel.

**2. Technologische Substitution.**
Hohe Eigenkapitalrenditen sind das Ergebnis von Skalen- und Netzwerkeffekten in Software, Plattformen und Marken. Generative KI senkt die Kosten, eine „gute genug" Alternative zu bauen, und greift damit exakt die Quelle jener ROE-Prämie an. Ein Screening auf *historisch* hohe Kapitalrendite kauft per Konstruktion die Gewinner der letzten Ära.

**3. Geopolitik.**
72% USA im Referenzindex. Eine US-Körperschaftsteuerreform, eine Digitalsteuer in der EU, eine kartellrechtliche Aufspaltung oder eine anhaltende Dollarabwertung trifft diese Position direkt — es gibt keinen Diversifikationspuffer.

**4. Zu optimistische Bewertungsannahme.**
Der Re-Rating-Term ist mit −2,5% bis 0,0% p.a. angesetzt. Historisch sind Multiple-Kompressionen aus vergleichbaren Ausgangsniveaus (18,5–19,4x Forward) schneller und tiefer verlaufen als über 15 Jahre linear verteilt. Die Obergrenze der Bandbreite — *gar keine* Kompression — ist die schwächste Einzelannahme des gesamten Modells.

**5. Bessere Alternative?**
- **VWCE / SPYI** — verzichtet auf den Quality-Tilt, deckt dafür EM mit ab und kostet 0,14–0,17%. Wenn man Quality nicht wirklich als Faktor will, ist das billiger und ehrlicher.
- **Ein Equal-Weight- oder World-ex-USA-Baustein** — würde die 72%-USA-Konzentration tatsächlich angreifen, statt sie zu reproduzieren.
- **XDEQ** ist derselbe Index zum selben Preis; die Wahl zwischen beiden ist eine Liquiditäts-, keine Exposure-Entscheidung.

---

## 2. EIMI — iShares Core MSCI EM IMI (22%) · `IE00BKM4GZ66`

**1. Warum die These falsch sein könnte.**
Der 40%-Bewertungsabschlag zu Developed Markets ist seit über einem Jahrzehnt da und hat sich nicht geschlossen. Ein dauerhafter Abschlag ist möglicherweise kein Fehler des Marktes, sondern eine korrekte Bepreisung von schwächerer Governance, Kapitalverkehrsrisiko und wiederkehrender Verwässerung der Altaktionäre. „Billig" ist kein Katalysator. Eine Mean-Reversion-Annahme über 15 Jahre kann schlicht nie eintreten.

**2. Technologische Substitution.**
EIMIs Ertragskern ist Halbleiter-Hardware: TSMC 12,86%, Samsung 7,40%, SK hynix 6,83% — zusammen rund 27% der Top-Holdings. Das ist keine breite Schwellenland-Diversifikation, das ist ein konzentrierter Fertigungszyklus. Ein Memory-Abschwung oder ein Fertigungsdurchbruch bei einem Wettbewerber trifft ein Viertel der Position.

**3. Geopolitik.**
Rund 28% China plus rund 17,5% Taiwan. **Eine Blockade oder ein Konflikt in der Taiwanstraße ist das größte Einzelrisiko des Gesamtportfolios** — und es sitzt ausgerechnet in dem Baustein, der als Diversifikator gedacht ist. Zusätzlich: ausländische Halter chinesischer Titel können durch Kapitalverkehrskontrollen oder Sanktionen faktisch enteignet werden, wie 2022 bei russischen Positionen geschehen.

**4. Zu optimistische Bewertungsannahme.**
Der positive Re-Rating-Term (0,0 bis +2,5% p.a.) ist der einzige im ganzen Modell. Er unterstellt, dass sich die Abschlagslücke wenigstens teilweise schließt. Schließt sie sich nicht, verliert die These ihren stärksten Pfeiler und EIMI ist ein 6–9%-Wachstumsvehikel mit hoher Volatilität. **Die Länderaufteilung stammt zudem nur aus Näherungsbereichen** („China ~25–30%") und ist explizit als Schätzung markiert.

**5. Bessere Alternative?**
- **EXCS (EM ex-China)** — eliminiert das China-Risiko, erhöht aber Taiwan/Korea/Indien und damit die Halbleiterkonzentration. Man tauscht ein Risiko gegen ein anderes.
- **EIMI + separate, kleinere China-Position** — genau die hier gewählte Konstruktion, weil sie die China-Dosis *steuerbar* macht.
- **FEMD** falls Ausschüttung gewünscht ist, mit einem Qualitätsgate statt eines reinen Renditescreenings.

---

## 3. GRID — First Trust Nasdaq Clean Edge Smart Grid Infrastructure (13%) · `IE000J80JTL1`

**1. Warum die These falsch sein könnte.**
Netzausbau ist zu einem großen Teil **politisch finanzierte Nachfrage**. Sie hängt an Regulierungsentscheidungen, Genehmigungsverfahren und Tarifgenehmigungen — nicht an einem Marktzyklus. Genehmigungsstaus bei Übertragungsleitungen sind in den USA und Europa seit Jahren das eigentliche Nadelöhr, nicht die Herstellkapazität. Die Auftragsbücher können voll aussehen und trotzdem nicht in Umsatz umschlagen. Zusätzlich: **~60% des Fonds stecken in zehn Titeln** — das ist keine Themen-Diversifikation, das ist ein konzentriertes Industriewetten-Bündel.

**2. Technologische Substitution.**
Dezentrale Erzeugung mit Speicher hinter dem Zähler, Rechenzentren mit eigener Gas- oder SMR-Versorgung und massive Effizienzgewinne bei KI-Inferenz könnten den prognostizierten Lastzuwachs deutlich dämpfen. Der Anstieg des Strombedarfs wird derzeit als quasi-sicher behandelt; das war er bei früheren Technologiezyklen auch.

**3. Geopolitik.**
Schwächste Angriffsfläche der sieben Positionen — Netzausbau ist überall gleichzeitig Innenpolitik. Aber: Kupfer, Aluminium, Stahl und Elektroblech sind Vorleistungen. Zölle oder Rohstoffpreisschocks schlagen direkt in die Margen von Schneider, Prysmian und Nexans durch. Zudem ist ein erheblicher Teil des Fonds europäisch — ein europäischer Fiskal- oder Energiepreisschock trifft ihn überproportional.

**4. Zu optimistische Bewertungsannahme.**
**Der ehrlichste Kritikpunkt: es wurde kein fondsspezifisches Bewertungsmaß erhoben.** Valuation 6/10 ist eine Schlussfolgerung, keine Messung, und ist in `bucket_assessments.json` als `confidence: low` markiert. Elektro-Industriewerte haben seit 2023 erheblich re-ratet. Sollte GRID näher an 30x als an 20x handeln, kippt der Bucket-Rang.

**5. Bessere Alternative?**
- **WIRE (Xtrackers, 0,35%)** — halber TER, Directa-Emittent. Aber unter vier Monate alt, unbekanntes Volumen, 43,7% Technologie statt Elektroausrüstung.
- **PIKA (VanEck, 0,55%)** — nur 25 Titel, USD 49m, drei Monate alt. Falsche Reife für eine Kernposition.
- **Einzeltitel** (Hitachi Energy über Hitachi, Siemens Energy, GE Vernova, Prysmian) — direkter, aber mit Einzeltitelrisiko und ohne Sparplanfähigkeit.

---

## 4. TDIV — VanEck Morningstar Developed Markets Dividend Leaders (13%) · `NL0011683594`

**1. Warum die These falsch sein könnte.**
**5,87% Forward-Rendite ist hoch genug, um verdächtig zu sein.** Eine Ausschüttungsrendite dieser Größe entsteht entweder aus echter Cashflow-Stärke oder daraus, dass der Markt Kürzungen einpreist. Diese Analyse konnte **die Ausschüttungsdeckung nicht prüfen** — das ist eine offene Lücke, keine beruhigte Frage. Die Top-Holdings (HSBC, Verizon, Nestlé, Pfizer, Shell) sind sämtlich Unternehmen mit strukturellen Fragezeichen: Bankbilanzrisiko, Telekom-Capex ohne Preissetzungsmacht, Patentklippen, Terminal-Value-Risiko bei Öl.

**2. Technologische Substitution.**
Shell steht dem Elektrifizierungstrend direkt entgegen, der in Position 3 gekauft wird — die beiden Positionen wetten teilweise gegeneinander. Verizon und die Telekombranche verlieren Preissetzungsmacht an Satelliten-Direktanbindung. Pfizer und Big Pharma stehen vor KI-getriebener Wirkstoffentwicklung, die die Eintrittsbarriere senkt.

**3. Geopolitik.**
Vergleichsweise robust — überwiegend domestisch regulierte Geschäftsmodelle. HSBC ist die Ausnahme: erhebliche Hongkong-/China-Exponierung mit direktem Sanktionsrisiko.

**4. Zu optimistische Bewertungsannahme.**
Das Wachstumsband ist mit 0,5–3,0% p.a. angesetzt. Die Untergrenze könnte immer noch zu freundlich sein: bei Dividendenkürzungen ist das *realisierte* Wachstum negativ, und die Rendite verschwindet zusammen mit dem Kurs. SEDYs 4,06% über fünf Jahre zeigt, wie das in der Praxis aussieht.

**5. Bessere Alternative?**
- **WTEQ (WisdomTree Global Quality Dividend Growth, 0,38%)** — screent auf Dividenden*wachstum* mit Qualitätsgates statt auf hohe laufende Rendite. Robuster, aber überlappt deutlich stärker mit dem Quality-Kern und leistet damit weniger Faktordiversifikation.
- **XDEV (MSCI World Enhanced Value, 0,25%)** — reiner Value-Faktor ohne Renditescreening. Günstiger und methodisch sauberer, falls es wirklich um den Faktor und nicht um Ausschüttung geht.
- **IDVY** — deutlich billiger bewertet (11,5x / 1,14x), aber nur 30 Titel.

---

## 5. SEMI — iShares MSCI Global Semiconductors (10%) · `IE000I8KRLL9`

**1. Warum die These falsch sein könnte.**
Halbleiter sind der **zyklischste Sektor im Portfolio** (Cyclicality 10/10, Hype Risk 10/10, Risikosumme 51 — der höchste Wert der Tabelle). Der Rekord-Capex von 2026–2028 ist ein *Angebots*-Aufbau. Historisch endet jeder Angebots-Aufbau dieser Größenordnung in Überkapazität. Die SEMI-Prognose von USD 229 Mrd. für 2028 — **+47% gegenüber 2027** — ist genau die Art von Extrapolation, die Zyklushöhepunkte markiert.

**2. Technologische Substitution.**
Effizientere Modellarchitekturen, On-Device-Inferenz und kundenspezifische ASICs bei den Hyperscalern greifen die Margen der Merchant-Anbieter an. Auf der Equipment-Seite ist das größere Risiko nicht Substitution, sondern **Digestion**: wenn die drei großen Kunden gleichzeitig pausieren, bricht die WFE-Nachfrage binnen zwei Quartalen ein.

**3. Geopolitik.**
Taiwan-Fertigungskonzentration plus ein Exportkontrollregime, das inzwischen auf beiden Seiten Standardinstrument ist. Chinesische Retorsion bei Gallium, Germanium und Seltenen Erden trifft die Lieferkette direkt. **Dieses Risiko ist zusätzlich zu dem, das bereits über EIMI im Portfolio steckt** — die Taiwan-Exponierung addiert sich über beide Positionen.

**4. Zu optimistische Bewertungsannahme.**
Der Abwertungs-Drag ist mit −6,0 bis −1,0% p.a. angesetzt. Bei ASML um 38–40x Forward und Lam Research zwischen 41x Forward und 65–76x Trailing könnte selbst −6% zu milde sein: eine Rückkehr auf 20x würde über 15 Jahre rund −4,5% p.a. kosten, über 10 Jahre etwa −6,5%. **Die Untergrenze der ETR-Bandbreite von 2,6% p.a. ist möglicherweise noch zu freundlich.**

**5. Bessere Alternative?**
- **Gar keine separate Position.** Der ehrlichste Bear Case: NVIDIA, Broadcom, TSMC, Samsung und SK hynix stecken bereits in IWQU und EIMI. Diversification 2/10 heißt, dass 10% SEMI großenteils Nachkauf ist. Wer das Portfolio vereinfachen will, streicht diese Position zuerst.
- **SMH** — konzentrierter (26 Titel), US-gelistetes Universum, schließt japanische und niederländische Equipment-Namen aus. Bei gleichem TER die schwächere Wahl.
- **Ein reiner Semicap-Equipment-UCITS-ETF** existiert im untersuchten Universum **nicht** — das wäre die eigentlich gewünschte „Picks-and-Shovels"-Umsetzung.

---

## 6. CNYA — iShares MSCI China A (7%) · `IE00BQT3WG13`

**1. Warum die These falsch sein könnte.**
Industrielle Leistungsfähigkeit und Aktionärsrendite sind in China seit zwei Jahrzehnten entkoppelt. China hat weltführende Kapazitäten in Batterien, Solar, EVs und Industrierobotern aufgebaut — und die A-Aktien haben über weite Strecken schlechter abgeschnitten als ein Sparbuch. **Der Grund ist strukturell:** ruinöser Binnenwettbewerb überträgt die Produktivitätsgewinne an die Kunden, nicht an die Eigentümer, und der Kapitalmarkt wird als Finanzierungsinstrument der Industriepolitik betrieben, nicht als Renditemechanismus. Earnings Quality 3/10 und Geopolitical Resilience 2/10 sind die niedrigsten Werte der gesamten Scoring-Tabelle.

**2. Technologische Substitution.**
Weniger Substitution als **Kommodifizierung**: chinesische Hersteller substituieren gegenseitig ihre Margen weg. Der Preiskrieg im EV-Sektor ist das Musterbeispiel — Absatzrekorde bei gleichzeitig verschwindender Profitabilität.

**3. Geopolitik.**
Das schärfste Risiko im Portfolio. Taiwan, Sekundärsanktionen, Exportkontrollen in beide Richtungen, Kapitalverkehrsbeschränkungen — und im Extremfall die Möglichkeit, dass ausländisch gehaltene Positionen über Nacht nicht mehr handelbar sind. Der russische Präzedenzfall von 2022 ist kein theoretisches Szenario mehr.

**4. Zu optimistische Bewertungsannahme.**
**Der schwächste Einzelwert der ganzen Scoring-Tabelle.** Valuation 8/10 ist mit `confidence: low` markiert, weil **kein aktuelles A-Aktien-KGV erhoben werden konnte**. Der Score stützt sich auf den allgemeinen EM-Abschlag. Sollten A-Aktien bereits zu Weltmarkt-Multiples handeln, verliert die Position ihre gesamte Begründung. Die einzige verfügbare Sektorangabe stammt zudem vom **November 2025** — neun Monate vor dem Erhebungsdatum.

**5. Bessere Alternative?**
- **Keine separate China-Position.** EIMI enthält bereits rund 28% China. Die 7% CNYA sind eine bewusste Übergewichtung *onshore*, und der Verzicht darauf ist eine völlig vertretbare Entscheidung.
- **KraneShares CSI China Internet** — anderes Segment (Offshore-Internet über VIE-Strukturen), mit zusätzlichem Rechtsrisiko: VIE-Halter besitzen keinen direkten Anteil am operativen Unternehmen.
- **EXCS + null China** — die konsequente Umsetzung, falls Geopolitik das dominierende Kriterium ist.

---

## 7. COPX — Global X Copper Miners (5%) · `IE0003Z9E2Y3`

**1. Warum die These falsch sein könnte.**
**Das Kupferdefizit ist keine unentdeckte Tatsache.** Es steht in jedem Rohstoff-Ausblick, und Kupfer handelt bereits in einer Spanne von USD 12.000–14.500/t. Die Aktien haben mit re-ratet. Ein weithin prognostiziertes Defizit *nach* dem Re-Rating zu kaufen ist ein materiell schlechteres Geschäft, als es davor zu kaufen. Hinzu kommt die Branchenrealität: Earnings Quality 2/10 — chronische Capex-Überschreitungen, keine Preissetzungsmacht, serielle Kapitalerhöhungen, Reserve-Abschreibungen. Die langfristige Kapitalrendite des Bergbaus ist schlecht, und das ist kein Zufall, sondern Struktur.

**2. Technologische Substitution.**
Aluminium-Substitution in Übertragungsleitungen und Motorwicklungen ist bei anhaltend hohen Kupferpreisen wirtschaftlich. Höhere Recyclingquoten, effizientere Motorentopologien und Feststoffbatterien mit geringerem Kupfergehalt dämpfen die Intensität pro Einheit. Die Elektrifizierungsnachfrage kann steigen, während die Kupferintensität sinkt.

**3. Geopolitik.**
Ressourcennationalismus in Chile, Peru, Panama, der DR Kongo und Indonesien — Lizenzentzüge und Lastenausgleichsforderungen sind wiederkehrende Ereignisse, keine Ausnahmen. **Wichtig für die Konzentrationsanalyse:** Kupferminen-Indizes sind in Kanada, Australien, den USA und Großbritannien *gelistet*, während die Minen in Lateinamerika und Afrika liegen. Die Länderaufteilung im Look-through unterschätzt das politische Risiko systematisch.

**4. Zu optimistische Bewertungsannahme.**
Das Wachstumsband von 2,0–7,0% p.a. ist in Wahrheit „Rohstoffpreis × Menge − Kosteninflation" und trägt fette Ränder auf beiden Seiten. Der Mittelwert der ETR-Bandbreite darf **nicht** als Erwartungswert gelesen werden. **Zusätzlich ungelöst: der TER-Konflikt 0,55% gegen 0,90%.** Über 15 Jahre kostet der Unterschied bei 5% Gewichtung mehrere hundert Euro und muss vor Kauf geklärt werden.

**5. Bessere Alternative?**
- **GDIG (VanEck S&P Global Mining, 0,50%)** — Directa-Emittent, breiter gestreut, aber nur ~4,3% Freeport und rund 10% Gold. Verwässert die These erheblich.
- **Physisches Kupfer über ETC** — eliminiert Minenbetriebsrisiko und Verwässerung, verzichtet dafür auf jeden operativen Hebel und trägt Rollkosten.
- **Gar keine Rohstoffposition** und stattdessen GRID auf 18% erhöhen — die Elektrifizierungsthese ohne die schlechte Kapitalrendite des Bergbaus. Angesichts von Earnings Quality 2/10 ist das die stärkste Alternative in dieser Liste.

---

## Übergreifende Bear Cases

**Was das gesamte Portfolio gleichzeitig trifft:**

1. **Taiwan.** EIMI (~17,5% Taiwan), SEMI (Fertigungskonzentration) und indirekt IWQU (Lieferketten) hängen an derselben Meerenge. Eine Blockade träfe rund 35–40% des Portfolios simultan. **Das ist die größte unkorrigierte Korrelation der Empfehlung**, und keine der sieben Positionen hedged sie.
2. **Ein anhaltend hohes Realzinsniveau.** Trifft REITs (nicht enthalten), Versorger in GRID, verschuldete Bergbaubetreiber und die Bewertung von Wachstumstiteln gleichzeitig. Interest Rate Sensitivity liegt bei fünf von neun Buckets bei 6 oder höher.
3. **Ein Fehlschlag der KI-Investitionswelle.** Träfe SEMI direkt, IWQU über die Mega-Cap-Gewichte und GRID über die Rechenzentrums-Lastprognose. Die Diversifikation zwischen diesen dreien ist geringer, als der Overlap-Wert von 0,121 vermuten lässt — er misst Portfolioüberschneidung, nicht gemeinsame Makro-Abhängigkeit.
4. **Die Datengrundlage selbst.** Mittlere Feldkonfidenz 0,429, 121 fehlende Pflichtfelder, drei ungelöste Quellenkonflikte, Look-through-Abdeckung 58%. Jede Zahl in dieser Empfehlung kann sich bei Prüfung gegen Primärquellen verschieben. **Das ist der Bear Case, der zuerst adressiert gehört** — vor jeder Kaufentscheidung.
