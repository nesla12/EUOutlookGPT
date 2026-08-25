# Kaufplan — das System

**1.000 EUR/Monat. 5 Positionen laufen vollautomatisch. 4× im Jahr zehn Minuten Handarbeit.**

Erzeugt von `src/portfolio/execution_plan.py`. Zahlen stammen aus der Pipeline. Keine Anlageberatung.

---

## Auf einen Blick

| | |
|---|---|
| **Automatisch (Directa PAC)** | 820 EUR/Monat auf 5 ETFs — einmal einrichten, dann nie wieder anfassen |
| **Manuell** | 180 EUR/Monat ansparen, 4× im Jahr in 2 Orders investieren |
| **Dein Zeitaufwand** | 0 Minuten monatlich · ~10 Minuten quartalsweise · ~30 Minuten jährlich |
| **Ausführungskosten** | 12 EUR/Jahr Gebühren + 24 EUR/Jahr Cash-Drag = **36 EUR = 0,30 %** der Einzahlungen |
| **Laufende Kosten** | 0,336 % gewichteter TER + 0,2 % imposta di bollo |

---

## Schritt 0 — Einmalig prüfen, bevor du irgendetwas einrichtest

Drei Dinge. Ohne die geht es nicht, und alle drei brauchen dich, nicht mich — die Daten waren nicht automatisiert abrufbar.

**① Sind GRID und COPX im Directa-PAC?**
Directa nennt als PAC-Emittenten u. a. iShares, VanEck, Xtrackers, Amundi, WisdomTree, Vanguard, Franklin Templeton, Fidelity, LGIM, BNP, State Street. **First Trust (GRID) und Global X (COPX) stehen auf keiner der abgerufenen Listen** — aber die Liste ist von 300+ auf 673–700+ gewachsen und State Street kam erst im Juni 2026 dazu. Also: offen, nicht ausgeschlossen.

→ Im Directa-Interface unter PAC nach `IE000J80JTL1` und `IE0003Z9E2Y3` suchen. **Sind sie da → Variante A. Sind sie nicht da → Variante B.** Beide sind unten vollständig ausgeführt.

**② Deckt jede Rate mindestens einen ganzen Anteil?**
Directa hat **keine Euro-Untergrenze** beim PAC — die Rate muss nur den Preis eines ganzen Anteils erreichen. Kritisch bei der kleinsten Position: **CNYA mit 70 EUR/Monat**. Liegt der Anteilspreis darüber, wird nicht ausgeführt.

→ Aktuellen Kurs prüfen. Falls > 70 EUR: CNYA auf 8 % (80 EUR) anheben und SEMI auf 9 % senken — die Analyse verträgt das, beide liegen im Toleranzband.

**③ Provisionsprofil auf „variabile" stellen.**
Für die manuellen Quartalsorders. Das variable Profil (0,19 %, min 1,50 / max 18 EUR) schlägt die 5-EUR-Flat bei **jeder** Order unter ~2.630 EUR. Deine Orders sind 150–390 EUR.

→ Konkret: GRID-Order 390 EUR kostet **1,50 statt 5,00 EUR**. COPX-Order 150 EUR ebenso. Über ein Jahr: 12 statt 40 EUR.

---

## Variante A — GRID und COPX sind PAC-fähig

**Dann ist alles automatisch und kostenlos. Einmal einrichten, fertig.**

Sieben PAC-Zeilen in Directa anlegen, Ausführungstag **15.**, monatlich:

| ISIN | ETF | EUR/Monat |
|---|---|---|
| `IE00BP3QZ601` | iShares Edge MSCI World Quality Factor | **300** |
| `IE00BKM4GZ66` | iShares Core MSCI EM IMI | **220** |
| `IE000J80JTL1` | First Trust Nasdaq Clean Edge Smart Grid | **130** |
| `NL0011683594` | VanEck Morningstar DM Dividend Leaders | **130** |
| `IE000I8KRLL9` | iShares MSCI Global Semiconductors | **100** |
| `IE00BQT3WG13` | iShares MSCI China A | **70** |
| `IE0003Z9E2Y3` | Global X Copper Miners | **50** |
| | **Summe** | **1.000** |

Ausführungskosten: **0 EUR**. Cash-Drag: **0 EUR**. Zeitaufwand nach Einrichtung: **null**, bis zum Jahres-Review.

---

## Variante B — GRID und COPX sind NICHT PAC-fähig

Das ist der Fall, für den unten alles ausgelegt ist. Zwei Tiers.

### Tier 1 — PAC, automatisch, 820 EUR/Monat

Fünf Zeilen in Directa, Ausführungstag **15.**, monatlich:

| ISIN | ETF | EUR/Monat | Rolle |
|---|---|---|---|
| `IE00BP3QZ601` | iShares Edge MSCI World Quality Factor (Acc) | **300** | Kern entwickelte Märkte |
| `IE00BKM4GZ66` | iShares Core MSCI EM IMI (Acc) | **220** | Kern Schwellenländer |
| `NL0011683594` | VanEck Morningstar DM Dividend Leaders (Dist) | **130** | Value-Gegenpol |
| `IE000I8KRLL9` | iShares MSCI Global Semiconductors (Acc) | **100** | Halbleiter breit |
| `IE00BQT3WG13` | iShares MSCI China A (Acc) | **70** | China onshore |
| | **Summe Tier 1** | **820** | |

Danach passiert monatlich: **nichts.** Sorge nur dafür, dass am 13. genug Geld auf dem Konto ist.

### Tier 2 — manuell, quartalsweise, 180 EUR/Monat angespart

Dauerauftrag über **180 EUR/Monat** auf dein Directa-Konto. Vier Mal im Jahr kaufst du davon:

| ISIN | ETF | EUR/Quartal | Gebühr | Kosten |
|---|---|---|---|---|
| `IE000J80JTL1` | First Trust Nasdaq Clean Edge Smart Grid | **390** | 1,50 | 0,39 % |
| `IE0003Z9E2Y3` | Global X Copper Miners | **150** | 1,50 | 1,00 % |
| | **Summe je Session** | **540** | **3,00** | |

**Termine: 15. Januar · 15. April · 15. Juli · 15. Oktober.** Fällt der 15. auf ein Wochenende oder einen Feiertag → nächster Handelstag. Gleicher Tag wie der PAC, damit du dir nur ein Datum merken musst.

> **Warum quartalsweise und nicht jährlich?** Jährlich wären nur 3 EUR Gebühren statt 12 — aber dann liegen 180 EUR/Monat im Schnitt ein halbes Jahr unverzinst herum. Dieser Cash-Drag kostet rund 62 EUR im Jahr. Quartalsweise ist die Gesamtkosten-Optimierung, nicht die Gebühren-Optimierung. Der Unterschied zur mathematisch exakt optimalen Lösung (GRID quartalsweise, COPX halbjährlich) beträgt **1 EUR im Jahr** — es dir einfacher zu machen ist das wert.

---

## Die Quartals-Session — Schritt für Schritt, ~10 Minuten

Immer am 15. (oder nächsten Handelstag), **zwischen 15:30 und 17:00 CET**.

> **Warum dieses Zeitfenster?** Da überlappen europäischer und US-Handel. Die Market Maker können sich gegen die Underlyings absichern, die Spreads sind am engsten. Vermeide die ersten 15 Minuten nach 09:00 und die letzten 15 vor 17:30 — dort sind die Spreads am weitesten.

**Für jede der beiden Orders:**

1. **ISIN eingeben** (`IE000J80JTL1`, dann `IE0003Z9E2Y3`) und prüfen, dass du auf **Borsa Italiana / ETFplus** in **EUR** bist.
2. **Spread checken.** Geld/Brief anschauen: `(Brief − Geld) / Brief`. Unter 0,30 % → kaufen. Über 0,50 % → 20 Minuten warten und nochmal schauen. Bleibt er weit → Kauf auf den nächsten Tag verschieben, nicht ins Weite kaufen.
3. **Immer Limit-Order, nie Market.** Limit = aktueller **Briefkurs + 0,15 %**. Bei einem Brief von 42,00 EUR also Limit 42,06 EUR.
4. **Stückzahl** = Betrag ÷ Limitkurs, **abgerundet**. 390 ÷ 42,06 = 9,27 → **9 Stück**. Der Rest bleibt auf dem Konto und läuft ins nächste Quartal.
5. **Order aufgeben, Ausführung abwarten**, dann Zeile in `orderjournal_vorlage.csv` eintragen.

**Wird nicht ausgeführt?** Limit auf Brief + 0,30 % anheben und erneut. Immer noch nicht → nächster Tag. Niemals in eine illiquide Phase hinein zur Market-Order wechseln.

---

## Der Jahres-Rhythmus — jeder Januar, ~30 Minuten

1. **Rebalancing über Zuflüsse, nie über Verkäufe.** Ist eine Position mehr als **5 Prozentpunkte** (Kern: IWQU, EIMI) bzw. **3 Prozentpunkte** (Satelliten) vom Ziel entfernt, verschiebe für die nächsten Monate die PAC-Raten — mehr in die untergewichtete, weniger in die übergewichtete. Nach dem Ausgleich zurück auf die Zielraten.
   > **Warum nicht verkaufen?** In Italien löst jeder Verkauf 26 % Kapitalertragsteuer aus, und ETF-Gewinne lassen sich nicht mit Verlusten verrechnen. Ein Rebalancing per Verkauf kostet dich echtes Geld für eine kosmetische Korrektur.
2. **TERs gegen die KIDs prüfen.** Besonders **COPX**: die Quellen widersprechen sich (0,55 % vs. 0,90 %). Über 15 Jahre ist das ein realer Betrag.
3. **Prüfen, ob GRID und COPX inzwischen PAC-fähig sind.** Die Liste wächst. Sobald ja → auf Variante A umstellen, Tier 2 entfällt.
4. **Fondsvolumen checken.** Fällt ein ETF unter ~100 Mio. EUR, steigt das Schließungsrisiko. Betrifft aktuell keine der sieben Positionen, aber es ist der billigste Check des Jahres.
5. **Einmal `python src/run_all.py` laufen lassen**, nachdem du `research/raw/` aktualisiert hast — die Empfehlung rechnet sich neu.

---

## Kostenübersicht

| Posten | pro Jahr | Anteil an 12.000 EUR Einzahlung |
|---|---|---|
| PAC-Ausführung (5 Positionen × 12) | 0 EUR | 0,00 % |
| Manuelle Orders (2 × 4 × 1,50 EUR) | 12 EUR | 0,10 % |
| Cash-Drag Tier 2 | 24 EUR | 0,20 % |
| **Summe Reibung** | **36 EUR** | **0,30 %** |
| Gewichteter TER (auf Depotwert) | — | 0,336 % |
| Imposta di bollo (auf Depotwert) | — | 0,200 % |

Zum Vergleich: mit dem 5-EUR-Flat-Profil statt „variabile" wären es 40 statt 12 EUR Gebühren. Der Profilwechsel in Schritt 0 ③ ist die höchstverzinste Minute dieses ganzen Projekts.

---

## Was du NICHT tun sollst

- **Nicht auf einen besseren Einstieg warten.** Der Sinn des Sparplans ist, dass die Frage nicht gestellt wird.
- **Nicht bei jedem Kurssturz nachjustieren.** Das Jahres-Rebalancing reicht. Zwei der sieben Positionen (COPX, CNYA) haben Drawdown-Risiken von 10 bzw. 9 von 10 — Einbrüche von 40 % sind dort erwartbares Verhalten, keine Fehlfunktion.
- **Keine Market-Orders.** Nie.
- **Nicht verkaufen, um zu rebalancieren.** Siehe Steuer oben.
- **Tier 2 nicht überspringen, weil es lästig ist.** GRID ist die höchstbewertete Position der ganzen Analyse (Bucket-Score 7,85). Wenn dir die Handarbeit zu viel wird, ist die richtige Antwort der Wechsel auf `IE000O7Q2E56` (Xtrackers WIRE, PAC-fähig, 0,35 % TER) — mit dem dokumentierten Nachteil, dass WIRE erst seit April 2026 existiert und tech-lastiger ist. Nicht: die Position ersatzlos streichen.

---

## Vor dem ersten Kauf noch offen

1. Directa-PAC-Verfügbarkeit von GRID und COPX → bestimmt Variante A oder B
2. CNYA-Anteilspreis vs. 70-EUR-Rate → ganze-Anteile-Regel
3. COPX-TER: 0,55 % oder 0,90 %
4. Steuerliche Behandlung Acc vs. Dist mit einem commercialista — TDIV ist ausschüttend, alle anderen thesaurierend

Vollständige Liste: [`data_gaps.md`](data_gaps.md) · Begründung der Allokation: [`final_recommendation.md`](final_recommendation.md) · Risiken je Position: [`bear_cases.md`](bear_cases.md)
