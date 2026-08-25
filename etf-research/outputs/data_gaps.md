# Offene Datenluecken und Quellenkonflikte

Automatisch erzeugt aus `research/raw/` durch `src/normalize/normalize.py`. 38 ETFs im Universum.

## Strukturelle Restriktion dieser Datenerhebung

- **Datum:** 2026-08-25
- **Kanal:** WebSearch result synthesis (search-engine summarisation of the listed pages)
- **Limitation:** Direct HTTP access to issuer / justETF / Morningstar pages was blocked by the execution environment's network egress policy. No factsheet PDF, no issuer API and no index-provider file could be downloaded or parsed. Every value in research/raw/ therefore has a maximum confidence of 'medium' and must be re-verified against the primary document before any real capital is committed. src/fetch/ contains the fetcher that does exactly that when run in an environment with network access.

## Quellenkonflikte (widerspruechliche Werte, nicht aufloesbar)

- **IWQU / aum_eur_m** — Conflicting figure of USD 4.20bn from a second source - different share class or date.
- **SMH_UCITS / top_holdings** — CONFLICT: a second snapshot dated 2026-06 gives NVIDIA 15.54%, TSMC 9.78%, Micron 7.27%, AMD 7.22%, Broadcom 6.53%, top-10 = 70.84%. The two are irreconcilable without the primary holdings file. The 10% cap in the index name bounds single names near 10% at rebalance, which favours the first snapshot; both are recorded and the field is low-confidence.
- **COPX / ter** — CONFLICT: one source states 0.55%, another 0.90%. Possibly different share classes. Must be verified before purchase - a 35bp error is material over 15 years.

## Fehlende Pflichtfelder je ETF

| ETF | Bucket | fehlende Felder | Ø Konfidenz | Look-through Vollstaendigkeit |
|---|---|---|---|---|
| XDEV | core_quality | aum_eur_m, country_weights, inception, n_holdings, sector_weights, top_holdings | 0.223 | 0.0 |
| XMME | emerging_markets | aum_eur_m, country_weights, inception, n_holdings, sector_weights, top_holdings | 0.223 | 0.0 |
| AEEM | emerging_markets | aum_eur_m, country_weights, inception, n_holdings, sector_weights, top_holdings | 0.297 | 0.0 |
| INFR | income_realassets | aum_eur_m, country_weights, n_holdings, sector_weights, ter, top_holdings | 0.15 | 0.0 |
| XDEQ | core_quality | country_weights, inception, n_holdings, sector_weights, top_holdings | 0.298 | 0.0 |
| FEMD | emerging_markets | aum_eur_m, country_weights, inception, n_holdings, top_holdings | 0.302 | 0.333 |
| WTEQ | income_realassets | aum_eur_m, country_weights, n_holdings, sector_weights, top_holdings | 0.224 | 0.0 |
| SPYI | core_quality | country_weights, n_holdings, sector_weights, top_holdings | 0.372 | 0.0 |
| IWQU | core_quality | country_weights, n_holdings, sector_weights, top_holdings | 0.336 | 0.0 |
| FUSA | core_quality | aum_eur_m, n_holdings, sector_weights, top_holdings | 0.372 | 0.333 |
| EXCS | emerging_markets | country_weights, n_holdings, sector_weights, top_holdings | 0.336 | 0.0 |
| NDIA | emerging_markets | metrics.fwd_pe, n_holdings, sector_weights, top_holdings | 0.435 | 0.333 |
| IFFF | china_asia | country_weights, n_holdings, sector_weights, top_holdings | 0.372 | 0.0 |
| WIRE | thematic | aum_eur_m, country_weights, n_holdings, top_holdings | 0.372 | 0.333 |
| BRIJ | thematic | aum_eur_m, country_weights, inception, n_holdings | 0.372 | 0.667 |
| REMX | thematic | country_weights, inception, n_holdings, sector_weights | 0.372 | 0.333 |
| JEPG | income_realassets | country_weights, n_holdings, sector_weights, top_holdings | 0.409 | 0.0 |
| TDVE | income_realassets | country_weights, n_holdings, sector_weights, top_holdings | 0.336 | 0.0 |
| VWCE | core_quality | n_holdings, sector_weights, top_holdings | 0.41 | 0.333 |
| FGQI | core_quality | country_weights, sector_weights, top_holdings | 0.37 | 0.0 |
| PIKA | thematic | country_weights, sector_weights, top_holdings | 0.469 | 0.0 |
| COPX | thematic | country_weights, inception, top_holdings | 0.41 | 0.333 |
| JEQP | income_realassets | n_holdings, sector_weights, top_holdings | 0.517 | 0.333 |
| IPRP | income_realassets | country_weights, n_holdings, top_holdings | 0.502 | 0.333 |
| SPYJ | income_realassets | country_weights, n_holdings, top_holdings | 0.502 | 0.333 |
| CNYA | china_asia | n_holdings, top_holdings | 0.521 | 0.667 |
| ASHR_UCITS | china_asia | sector_weights, top_holdings | 0.521 | 0.333 |
| RBOT | thematic | aum_eur_m, country_weights | 0.536 | 0.667 |
| ROBG | thematic | aum_eur_m, country_weights | 0.448 | 0.667 |
| GDIG | thematic | country_weights, inception | 0.503 | 0.667 |
| IDVY | income_realassets | country_weights, top_holdings | 0.592 | 0.333 |
| TDIV | income_realassets | country_weights, sector_weights | 0.531 | 0.333 |
| SWDA | core_quality | n_holdings | 0.549 | 1.0 |
| EIMI | emerging_markets | sector_weights | 0.587 | 0.667 |
| SEDY | emerging_markets | country_weights | 0.693 | 0.667 |
| SMH_UCITS | thematic | country_weights | 0.579 | 0.667 |
| SEMI | thematic | country_weights | 0.636 | 0.667 |
| GRID | thematic | country_weights | 0.57 | 0.667 |

## ETFs ohne verwertbare Look-through-Daten

Fuer diese Positionen kann die Overlap-Analyse **keine** Aussage treffen. Jede Konzentrationszahl, die sie enthaelt, ist entsprechend unvollstaendig.

- `AEEM` — Amundi MSCI Emerging Markets Swap UCITS ETF EUR Acc
- `ASHR_UCITS` — Xtrackers Harvest CSI 300 UCITS ETF 1D
- `COPX` — Global X Copper Miners UCITS ETF USD Accumulating
- `EXCS` — iShares MSCI EM ex-China UCITS ETF USD (Acc)
- `FEMD` — Fidelity Emerging Markets Quality Income UCITS ETF USD (Dist)
- `FGQI` — Fidelity Global Quality Income UCITS ETF (Dist)
- `FUSA` — Fidelity US Quality Income UCITS ETF USD (Acc)
- `IDVY` — iShares Euro Dividend UCITS ETF EUR (Dist)
- `IFFF` — iShares MSCI AC Far East ex-Japan UCITS ETF USD (Dist)
- `INFR` — iShares Global Infrastructure UCITS ETF USD (Dist)
- `IPRP` — iShares European Property Yield UCITS ETF EUR (Dist)
- `IWQU` — iShares Edge MSCI World Quality Factor UCITS ETF USD (Acc)
- `JEPG` — JPMorgan Global Equity Premium Income Active UCITS ETF USD (dist)
- `JEQP` — JPMorgan Nasdaq Equity Premium Income Active UCITS ETF USD (dist)
- `NDIA` — iShares MSCI India UCITS ETF USD (Acc)
- `PIKA` — VanEck Electrification and Power Infrastructure UCITS ETF Acc
- `REMX` — VanEck Rare Earth and Strategic Metals UCITS ETF A
- `SPYI` — State Street SPDR MSCI ACWI IMI UCITS ETF (Acc)
- `SPYJ` — State Street SPDR Dow Jones Global Real Estate UCITS ETF (Dist)
- `TDIV` — VanEck Morningstar Developed Markets Dividend Leaders UCITS ETF
- `TDVE` — VanEck Morningstar Developed Markets ex-US Dividend Leaders UCITS ETF A (Acc)
- `VWCE` — Vanguard FTSE All-World UCITS ETF (USD) Accumulating
- `WIRE` — Xtrackers Electrification Technologies & Smart Grid UCITS ETF 1C
- `WTEQ` — WisdomTree Global Quality Dividend Growth UCITS ETF USD
- `XDEQ` — Xtrackers MSCI World Quality UCITS ETF 1C
- `XDEV` — Xtrackers MSCI World Value UCITS ETF 1C
- `XMME` — Xtrackers MSCI Emerging Markets UCITS ETF 1C

## Handelbarkeit / Sparplanfaehigkeit — requires manual verification

- **GRID** (First Trust): First Trust is NOT in the issuer list published for Directa's commission-free ETF savings plan. First Trust products ARE listed on Borsa Italiana ETFplus. PAC eligibility REQUIRES MANUAL VERIFICATION.
- **BRIJ** (Global X): Global X is NOT in the issuer list published for Directa's commission-free ETF savings plan. REQUIRES MANUAL VERIFICATION.
- **COPX** (Global X): Global X is NOT in the issuer list published for Directa's commission-free ETF savings plan. REQUIRES MANUAL VERIFICATION.
