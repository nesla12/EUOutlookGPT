# Quellenverzeichnis

Erzeugt von `src/normalize/make_sources.py`. Jeder Datenpunkt in `research/raw/` referenziert eine Quellen-ID aus diesem Verzeichnis.

## Erhebungskontext

- **Datum:** 2026-08-25
- **Kanal:** WebSearch result synthesis (search-engine summarisation of the listed pages)

> Direct HTTP access to issuer / justETF / Morningstar pages was blocked by the execution environment's network egress policy. No factsheet PDF, no issuer API and no index-provider file could be downloaded or parsed. Every value in research/raw/ therefore has a maximum confidence of 'medium' and must be re-verified against the primary document before any real capital is committed. src/fetch/ contains the fetcher that does exactly that when run in an environment with network access.

## Quellenregister

| ID | Quelle | Tier | URL | verwendete Felder | Konfidenzverteilung |
|---|---|---|---|---|---|
| `S1` | justETF ETF profile pages | `secondary_aggregator` | https://www.justetf.com/en/etf-profile.html?isin={isin} | 140 | high:26, low:31, medium:83 |
| `S2` | iShares / BlackRock product pages and factsheets | `etf_issuer` | https://www.ishares.com | 27 | high:12, low:7, medium:8 |
| `S3` | VanEck product pages and factsheets | `etf_issuer` | https://www.vaneck.com | 17 | high:4, low:3, medium:10 |
| `S4` | Morningstar ETF quote/portfolio pages | `secondary_aggregator` | https://global.morningstar.com | 7 | low:4, medium:3 |
| `S5` | stockanalysis.com holdings pages | `secondary_aggregator` | https://stockanalysis.com | 14 | low:2, medium:12 |
| `S6` | Fidelity UK factsheet-data pages | `secondary_aggregator` | https://www.fidelity.co.uk/factsheet-data | 2 | medium:2 |
| `S7` | State Street / SPDR factsheets | `etf_issuer` | https://www.ssga.com | 4 | high:2, medium:2 |
| `S8` | MSCI index factsheets | `index_provider` | https://www.msci.com/indexes | 5 | high:2, medium:3 |
| `S9` | Siblis Research valuation datasets | `secondary_aggregator` | https://siblisresearch.com | 2 | low:1, medium:1 |
| `S10` | J.P. Morgan Asset Management product pages | `etf_issuer` | https://am.jpmorgan.com | 4 | high:3, medium:1 |
| `S11` | Directa SIM - PAC in ETF product and help pages | `primary_broker` | https://www.directa.it/prodotti-strumenti-finanziari/pac-in-etf | 0 | — |
| `S12` | ETF Stream / ETF Express / RankiaPro launch coverage | `secondary_press` | https://www.etfstream.com | 1 | medium:1 |
| `S13` | First Trust product pages | `etf_issuer` | https://www.ftportfolios.com | 4 | low:1, medium:3 |
| `S14` | DWS / Xtrackers product pages | `etf_issuer` | https://etf.dws.com | 7 | high:1, low:5, medium:1 |
| `S15` | Global X ETFs Europe product pages | `etf_issuer` | https://globalxetfs.eu | 3 | low:1, medium:2 |
| `S16` | SEMI industry equipment forecasts | `primary_industry` | https://www.semi.org | 0 | — |
| `S17` | S&P Global Commodity Insights | `secondary_research` | https://www.spglobal.com | 0 | — |
| `S18` | WisdomTree product pages | `etf_issuer` | https://www.wisdomtree.com | 2 | low:1, medium:1 |
| `S19` | Borsa Italiana ETFplus listing notices | `primary_exchange` | https://www.borsaitaliana.it | 1 | medium:1 |
| `S20` | IEA critical minerals commentary | `primary_policy` | https://www.iea.org | 0 | — |
| `S21` | Fidelity International KIID / product docs | `etf_issuer` | https://www.fidelityinternational.com | 4 | high:1, low:3 |
| `S22` | Amundi ETF product pages | `etf_issuer` | https://www.amundietf.lu | 1 | high:1 |
| `S23` | Adamas Intelligence rare earth magnet outlook | `secondary_research` | https://www.adamasintel.com | 0 | — |
| `S24` | Cbonds ETF reference pages | `secondary_aggregator` | https://cbonds.com/etf/ | 0 | — |
| `S25` | SEC EDGAR NPORT-P filings (VanEck ETF Trust, US sister funds) | `primary_regulatory` | https://www.sec.gov/Archives/edgar | 1 | medium:1 |

`derived` bezeichnet Werte, die aus einem anderen Feld berechnet wurden (z. B. EUR aus USD). Sie sind keine berichteten Werte und stets `low`.

## Tier-Definitionen

| Tier | Bedeutung |
|---|---|
| `primary_regulatory` | Aufsichtsrechtliche Einreichung (SEC EDGAR NPORT-P) |
| `primary_exchange` | Börsenmitteilung (Borsa Italiana ETFplus) |
| `primary_broker` | Angaben des Brokers selbst (Directa) |
| `primary_policy` | Behörde / internationale Organisation (IEA) |
| `primary_industry` | Branchenverband mit eigener Erhebung (SEMI) |
| `index_provider` | Indexanbieter (MSCI) |
| `etf_issuer` | Emittent (iShares, VanEck, SPDR, Xtrackers, Fidelity, …) |
| `secondary_research` | Research-Häuser (S&P Global, Adamas) |
| `secondary_aggregator` | Datenaggregatoren (justETF, Morningstar, Cbonds, …) |
| `secondary_press` | Fachpresse (ETF Stream, ETF Express) |
| `estimate` | Eigene Schätzung — im Datensatz explizit markiert |

## Modell-Inputs (keine erhobenen Daten)

Zwei Dateien enthalten bewusst **Annahmen statt Messwerte**. Sie sind als Modell gekennzeichnet und werden in allen Ausgaben getrennt von gemessenen Daten geführt:

| Datei | Zweck | Konfidenz |
|---|---|---|
| `research/raw/exposure_vectors.json` | Bildet jeden ETF auf gemeinsame Exposure-Faktoren ab, damit paarweiser Overlap berechenbar wird, obwohl vollständige Holdings-Dateien fehlen. | low–high je ETF, je Fonds ausgewiesen |
| `research/raw/dimension_geography.json` | Bildet Exposure-Faktoren auf Länder- und Sektorgewichte ab, damit die Konzentrationstests über 100% des Portfolios laufen können. | low–medium |
| `research/raw/bucket_assessments.json` | 0–10-Bewertungen je Bucket. Jede Teilnote trägt Begründung und Konfidenz. | je Teilnote ausgewiesen |

## Vollständiger Feld-Index

<details><summary>Welches Feld stammt aus welcher Quelle (aufklappen)</summary>

**`S1`** — justETF ETF profile pages

`AEEM.dist_policy`, `AEEM.ter`, `ASHR_UCITS.aum_eur_m`, `ASHR_UCITS.dist_policy`, `ASHR_UCITS.inception`, `ASHR_UCITS.ter`, `BRIJ.dist_policy`, `BRIJ.sector_weights`, `BRIJ.ter`, `BRIJ.top_holdings`, `CNYA.aum_eur_m`, `CNYA.dist_policy`, `CNYA.inception`, `CNYA.ter`, `COPX.aum_eur_m`, `COPX.dist_policy`, `COPX.sector_weights`, `COPX.ter`, `EIMI.aum_eur_m`, `EIMI.dist_policy`, `EIMI.inception`, `EIMI.ter`, `EXCS.aum_eur_m`, `EXCS.dist_policy`, `EXCS.inception`, `EXCS.ter`, `FEMD.dist_policy`, `FEMD.metrics.div_yield`, `FEMD.sector_weights`, `FEMD.ter`, `FGQI.aum_eur_m`, `FGQI.dist_policy`, `FGQI.inception`, `FGQI.metrics.div_yield`, `FGQI.n_holdings`, `FGQI.ter`, `FUSA.dist_policy`, `FUSA.inception`, `FUSA.ter`, `GDIG.dist_policy`, `GDIG.ter`, `GRID.aum_eur_m`, `GRID.dist_policy`, `GRID.inception`, `GRID.ter`, `GRID.top_holdings`, `IDVY.aum_eur_m`, `IDVY.inception`, `IDVY.metrics.beta_3y`, `IDVY.metrics.pb`, `IDVY.metrics.pe_trailing`, `IDVY.sector_weights`, `IDVY.ter`, `IFFF.aum_eur_m`, `IFFF.dist_policy`, `IFFF.inception`, `IFFF.ter`, `INFR.dist_policy`, `INFR.inception`, `IPRP.aum_eur_m`, `IPRP.inception`, `IPRP.metrics.div_yield`, `IPRP.ter`, `IWQU.aum_eur_m`, `IWQU.dist_policy`, `IWQU.inception`, `IWQU.ter`, `JEPG.aum_eur_m`, `JEPG.inception`, `JEPG.ter`, `JEQP.aum_eur_m`, `JEQP.dist_policy`, `JEQP.inception`, `JEQP.metrics.div_yield`, `JEQP.ter`, `NDIA.aum_eur_m`, `NDIA.dist_policy`, `NDIA.inception`, `NDIA.ter`, `RBOT.dist_policy`, `RBOT.inception`, `RBOT.metrics.pe_trailing`, `RBOT.n_holdings`, `RBOT.ter`, `REMX.aum_eur_m`, `REMX.dist_policy`, `REMX.ter`, `ROBG.dist_policy`, `ROBG.inception`, `ROBG.n_holdings`, `ROBG.replication`, `ROBG.sector_weights`, `ROBG.ter`, `ROBG.top_holdings`, `SEDY.inception`, `SEMI.dist_policy`, `SEMI.inception`, `SEMI.n_holdings`, `SEMI.ter`, `SEMI.top_holdings`, `SMH_UCITS.dist_policy`, `SMH_UCITS.inception`, `SMH_UCITS.ter`, `SPYI.aum_eur_m`, `SPYI.dist_policy`, `SPYI.inception`, `SPYI.ter`, `SPYJ.aum_eur_m`, `SPYJ.inception`, `SPYJ.metrics.div_yield`, `SPYJ.ter`, `SWDA.aum_eur_m`, `SWDA.dist_policy`, `SWDA.inception`, `SWDA.ter`, `TDIV.aum_eur_m`, `TDIV.inception`, `TDIV.ter`, `TDVE.aum_eur_m`, `TDVE.dist_policy`, `TDVE.inception`, `TDVE.ter`, `VWCE.aum_eur_m`, `VWCE.country_weights`, `VWCE.dist_policy`, `VWCE.inception`, `VWCE.replication`, `VWCE.ter`, `WIRE.dist_policy`, `WIRE.sector_weights`, `WIRE.ter`, `WTEQ.inception`, `WTEQ.ter`, `XDEQ.aum_eur_m`, `XDEQ.dist_policy`, `XDEQ.ter`, `XDEV.dist_policy`, `XDEV.ter`, `XMME.dist_policy`, `XMME.ter`

**`S2`** — iShares / BlackRock product pages and factsheets

`CNYA.replication`, `EIMI.replication`, `EXCS.replication`, `IDVY.dist_policy`, `IDVY.metrics.div_yield`, `IDVY.n_holdings`, `IDVY.replication`, `IFFF.replication`, `INFR.replication`, `IPRP.dist_policy`, `IPRP.replication`, `IPRP.sector_weights`, `IWQU.replication`, `NDIA.replication`, `RBOT.replication`, `SEDY.aum_eur_m`, `SEDY.aum_usd_m`, `SEDY.dist_policy`, `SEDY.metrics.div_yield`, `SEDY.n_holdings`, `SEDY.replication`, `SEDY.ter`, `SEMI.aum_eur_m`, `SEMI.aum_usd_m`, `SEMI.replication`, `SEMI.sector_weights`, `SWDA.replication`

**`S3`** — VanEck product pages and factsheets

`GDIG.aum_usd_m`, `GDIG.n_holdings`, `GDIG.replication`, `GDIG.sector_weights`, `PIKA.aum_usd_m`, `PIKA.dist_policy`, `PIKA.n_holdings`, `PIKA.replication`, `PIKA.ter`, `REMX.replication`, `SMH_UCITS.aum_eur_m`, `SMH_UCITS.aum_usd_m`, `SMH_UCITS.replication`, `SMH_UCITS.sector_weights`, `TDIV.dist_policy`, `TDIV.replication`, `TDVE.replication`

**`S4`** — Morningstar ETF quote/portfolio pages

`CNYA.sector_weights`, `SEDY.sector_weights`, `SEDY.top_holdings`, `SMH_UCITS.concentration.top10_pct`, `SMH_UCITS.n_holdings`, `SMH_UCITS.top_holdings`, `SWDA.metrics.pe_trailing`

**`S5`** — stockanalysis.com holdings pages

`EIMI.country_weights`, `EIMI.metrics.pb`, `EIMI.metrics.pe_trailing`, `EIMI.n_holdings`, `EIMI.top_holdings`, `GDIG.top_holdings`, `JEQP.metrics.pe_underlying`, `SEDY.metrics.ret_1y`, `SEDY.metrics.ret_5y_ann`, `SEDY.metrics.ret_since_incep_ann`, `TDIV.concentration.top10_pct`, `TDIV.metrics.div_yield`, `TDIV.n_holdings`, `TDIV.top_holdings`

**`S6`** — Fidelity UK factsheet-data pages

`RBOT.sector_weights`, `RBOT.top_holdings`

**`S7`** — State Street / SPDR factsheets

`SPYI.replication`, `SPYJ.dist_policy`, `SPYJ.replication`, `SPYJ.sector_weights`

**`S8`** — MSCI index factsheets

`CNYA.country_weights`, `NDIA.country_weights`, `SWDA.country_weights`, `SWDA.sector_weights`, `SWDA.top_holdings`

**`S9`** — Siblis Research valuation datasets

`EIMI.metrics.fwd_pe`, `SWDA.metrics.fwd_pe`

**`S10`** — J.P. Morgan Asset Management product pages

`JEPG.dist_policy`, `JEPG.replication`, `JEQP.country_weights`, `JEQP.replication`

**`S12`** — ETF Stream / ETF Express / RankiaPro launch coverage

`PIKA.inception`

**`S13`** — First Trust product pages

`GRID.concentration.top10_pct`, `GRID.n_holdings`, `GRID.replication`, `GRID.sector_weights`

**`S14`** — DWS / Xtrackers product pages

`ASHR_UCITS.country_weights`, `ASHR_UCITS.n_holdings`, `ASHR_UCITS.replication`, `WIRE.replication`, `XDEQ.replication`, `XDEV.replication`, `XMME.replication`

**`S15`** — Global X ETFs Europe product pages

`BRIJ.replication`, `COPX.n_holdings`, `COPX.replication`

**`S18`** — WisdomTree product pages

`WTEQ.dist_policy`, `WTEQ.replication`

**`S19`** — Borsa Italiana ETFplus listing notices

`WIRE.inception`

**`S21`** — Fidelity International KIID / product docs

`FEMD.replication`, `FGQI.replication`, `FUSA.country_weights`, `FUSA.replication`

**`S22`** — Amundi ETF product pages

`AEEM.replication`

**`S25`** — SEC EDGAR NPORT-P filings (VanEck ETF Trust, US sister funds)

`REMX.top_holdings`

**`derived`** — derived

`GDIG.aum_eur_m`, `PIKA.aum_eur_m`

</details>
