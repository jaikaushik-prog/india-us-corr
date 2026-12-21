# EWY — three-month validation

I selected June, July and August 2026, the latest three calendar months for which all four ETF datasets have reported N-PORT values. This is a small cross-check, not validation of every historical month.

I reread Item B.6 in the original SEC filings and recalculated net flows as sales minus redemptions, excluding reinvestments. All three amounts matched the saved N-PORT CSV exactly.

I then compared the same months with the publicly displayed estimates from [CompaniesMarketCap](https://companiesmarketcap.com/ishares-msci-south-korea-etf/fund-flows/), which uses changes in shares outstanding and closing market prices (Sparcero data), rather than extracting reported sales and redemptions from N-PORT. Market price rather than NAV and differences in reporting conventions can affect the comparison; underlying input suppliers may overlap. These are external estimates, not independent regulatory measurements.

## Results

All monetary figures are in USD millions. The percentage difference is the absolute difference divided by the absolute SEC flow, multiplied by 100. The percentage is not defined when SEC flow is zero.

| Month | SEC flow | External estimate | Absolute percentage difference | Direction agrees? |
| --- | ---: | ---: | ---: | --- |
| 2026-06 | 743.63 | -491.30 | 166.07% | No |
| 2026-07 | 4,778.93 | 4,750.00 | 0.61% | Yes |
| 2026-08 | 377.74 | 356.10 | 5.73% | Yes |

July and August agree in direction. There is a substantial June discrepancy, discussed below; the original SEC filing confirms the reported June value.

## Additional evidence

July also agrees with [ETF.com's July 2026 monthly flow report](https://www.etf.com/sections/monthly-etf-flows/etf-inflows-hit-191b-july-2026-total-nears-13-trillion), which reports approximately +USD 4.8 billion.

**June discrepancy:** The SEC filing reports USD 743,626,378.15 in sales and zero redemptions. CompaniesMarketCap instead estimates -USD 491.3 million. The existing issuer estimate is +USD 729.14 million. As a diagnostic, the same alternate publication reports approximately -USD 1.59 billion in May. Its May–June total is therefore -USD 2.0813 billion, versus -USD 2.0989 billion in N-PORT (approximately 0.84% difference). This suggests that differences in the allocation of flows across the month boundary or the provider's input data may contribute to the discrepancy, but does not establish the cause. I retain the N-PORT figure.

A conditional check using [YCharts' trailing 12-month flows](https://ycharts.com/companies/EWY/1_year_fund_level_flows), sourced from [Lipper](https://go.ycharts.com/knowledge-base/etf-etn-data), supports a positive June figure: the June 2026 trailing total (USD 5.649 billion) less the May 2026 trailing total (USD 5.917 billion), plus the June 2025 SEC flow (USD 996.789 million), implies approximately +USD 728.8 million. This is not a wholly independent monthly observation because it uses a historical SEC amount and rounded trailing totals.

## Sources and data use

The cross-source-validation.csv file records the three comparisons, original SEC sales and redemptions, and links to each filing and the external estimate. The checks are dated 21 December 2026. The primary N-PORT and combined flows have not been changed.

The CompaniesMarketCap figures are limited numerical observations for validation commentary, with attribution. [Its terms](https://companiesmarketcap.com/terms-of-service/) permit attributed editorial use, but other reuse may require permission. No complete secondary dataset or article text is reproduced.
