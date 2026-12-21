# SPY — three-month validation

I selected June, July and August 2026, the latest three calendar months for which all four ETF datasets have reported N-PORT values. This is a small cross-check, not validation of every historical month.

I reread Item B.6 in the original SEC filings and recalculated net flows as sales minus redemptions, excluding reinvestments. All three amounts matched the saved N-PORT CSV exactly.

I then compared the same months with the publicly displayed estimates from [CompaniesMarketCap](https://companiesmarketcap.com/spdr-sp-500-etf/fund-flows/), which uses changes in shares outstanding and closing market prices (Sparcero data), rather than extracting reported sales and redemptions from N-PORT. Market price rather than NAV and differences in reporting conventions can affect the comparison; underlying input suppliers may overlap. These are external estimates, not independent regulatory measurements.

## Results

All monetary figures are in USD millions. The percentage difference is the absolute difference divided by the absolute SEC flow, multiplied by 100. The percentage is not defined when SEC flow is zero.

| Month | SEC flow | External estimate | Absolute percentage difference | Direction agrees? |
| --- | ---: | ---: | ---: | --- |
| 2026-06 | 6,726.91 | 6,550.00 | 2.63% | Yes |
| 2026-07 | 14,628.19 | 14,640.00 | 0.08% | Yes |
| 2026-08 | -4,614.29 | -4,800.00 | 4.02% | Yes |

All three market-price estimates agree in direction and are within 5%. Separate industry and news reports agree at their displayed precision, although one June report conflicts.

## Additional evidence

I also found full-calendar-month industry and news reports for all three dates:

| Month | Published flow (USD billions) | Source |
| --- | ---: | --- |
| June 2026 | +6.7 | [Asset Management News, 2 July 2026](https://asset-management-news.com/markets/us-etfs-record-inflows-196b-june/), citing State Street |
| July 2026 | +14.63 | [Ultumus July 2026 ETF flow report](https://www.ultumus.com/insights/global-etf-flows-monthly-report-july-2026) |
| August 2026 | -4.61 | [Ultumus August 2026 ETF flow report](https://www.ultumus.com/insights/etf-fund-flows-august-2026-voo-takes-27.5bn-as-vanguard-closes-on-ishares) |

All three agree with the SEC amounts when rounded to the displayed precision. One conflicting reference was found: [Ultumus' June walkthrough](https://insights.ultumus.com/feed/what-june-2026-tells-us-about-the-etf-market-a-full-walkthrough) reports -USD 10.79 billion. The original June SEC report and the State Street figure reported by Asset Management News support a positive flow instead. The reason for the conflicting result hasn't been confirmed; the SEC figure is retained.

## Sources and data use

The cross-source-validation.csv file records the three comparisons, original SEC sales and redemptions, and links to each filing and the external estimate. The checks are dated 21 December 2026. The primary N-PORT and combined flows have not been changed.

The CompaniesMarketCap figures are limited numerical observations for validation commentary, with attribution. [Its terms](https://companiesmarketcap.com/terms-of-service/) permit attributed editorial use, but other reuse may require permission. No complete secondary dataset or article text is reproduced.
