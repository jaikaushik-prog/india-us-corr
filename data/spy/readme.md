# SPY flows

This folder contains the flow data for SPY (State Street SPDR S&P 500 ETF Trust), an ETF by State Street that tracks the S&P 500 Index.

A similar approach has been employed with INDA, EWY and EWT as well.

I could find reported official data from July 2019 to September 2026. Seeing that many backtests in the original report go back to 2015, I also wanted to estimate the flows back to January 2015.

I understood flows as a continuous sum of the change in shares outstanding multiplied by the NAV per share:

$$F=\int V(t)\,dS(t)$$

The issuer-derived estimates are documented as a discrete approximation using **daily** observations:

$$\widehat F_m=\sum_{d\in m}(S_d-S_{d-1})V_d$$

The folder contains the CSV of these derived monthly flows, but I have not uploaded the raw data from State Street. I have discussed the accuracy and redistribution policy further ahead.

I have kept the estimates separate from the reported "clean" data.

## What each file does

1. **spy-nport.csv:** Reported net flows (sales less redemptions) derived from SEC N-PORT filings. This runs from July 2019 to September 2026. I use this as the reported reference data.
2. **spy-issuer.csv:** Estimates derived from issuer data, from January 2015 to November 2026.
3. **spy-best.csv:** A combination of the two: N-PORT wherever available and issuer estimates for January 2015–June 2019 and October–November 2026.
4. **error/error_estimation.docx:** Explains the estimate, the error calculations and the results.
5. **error/error_monthly.csv:** Compares the two series month by month, with signed, absolute and percentage errors.
6. **error/error_graph.jpg:** Plots monthly percentage and absolute monetary errors.
7. **quarterly/:** Contains quarterly versions of the three flow CSVs, formed by summing the flows of complete calendar quarters, and `error_quarterly.csv`, which compares the quarterly estimates against N-PORT.
8. **sources/:** Contains `sec-nport-extracted.csv`, with the raw sales, redemptions and reinvestment figures from SEC N-PORT filings and links to the original filings. The preparation script uses this file to calculate the N-PORT net flows.

9. **validation/:** Comparison of three months against separately published flow estimates, with source links and differences.

The quarterly N-PORT series runs from Q3 2019 to Q3 2026; the issuer and combined series run from Q1 2015 to Q3 2026.

All flow CSVs are in the requested four-column format: `date,market,net_flow,unit`, with flows in USD and dates at the end of the period.

## Error estimation

I compared the two series over the 87 overlapping months.

| Measure | Monthly | Quarterly |
| --- | ---: | ---: |
| Normalised root mean square error (NRMSE) | 1.32% | 1.47% |
| Nonzero reference flows within ±5% error | 74/87 (85.06%) | 23/29 (79.31%) |
| Median absolute percentage error | 1.04% | 1.86% |

The direction matches in 86 of 87 months and all 29 quarters. The largest relative errors occur when reported net flows are small. The historical agreement supports the estimation method, but does not guarantee the same accuracy before July 2019.

## Cross-source validation

I compared June, July and August 2026 with a separately published source of flow estimates. All three market-price estimates agree in direction and are within 5%. Separate industry and news reports agree at their displayed precision, although one June report conflicts. Details and sources are in [validation/validation.md](validation/validation.md).

## Sources

- [SEC N-PORT filings](https://www.sec.gov/data-research/sec-markets-data/form-n-port-data-sets), Item B.6.
- [State Street issuer data (historical NAV and shares outstanding)](https://www.ssga.com/library-content/products/fund-data/etfs/us/navhist-us-en-spy.xlsx).

The issuer-derived CSVs contain calculated flow estimates, not State Street's original NAV or shares outstanding dataset. I couldn't confirm whether it is permitted to use derived estimates.

The companion `prepare_spy.py` reconstructs the N-PORT and combined flows, quarterly CSVs, error CSVs and graph using the included SEC source data and issuer-derived monthly estimates.
