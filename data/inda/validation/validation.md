# INDA — three-month validation

I selected June, July and August 2026, the latest three calendar months for which all four ETF datasets have reported N-PORT values. This is a small cross-check, not validation of every historical month.

I reread Item B.6 in the original SEC filings and recalculated net flows as sales minus redemptions, excluding reinvestments. All three amounts matched the saved N-PORT CSV exactly.

I then compared the same months with the publicly displayed estimates from [CompaniesMarketCap](https://companiesmarketcap.com/ishares-msci-india-etf/fund-flows/), which uses changes in shares outstanding and closing market prices (Sparcero data), rather than extracting reported sales and redemptions from N-PORT. Market price rather than NAV and differences in reporting conventions can affect the comparison; underlying input suppliers may overlap. These are external estimates, not independent regulatory measurements.

## Results

All monetary figures are in USD millions. The percentage difference is the absolute difference divided by the absolute SEC flow, multiplied by 100. The percentage is not defined when SEC flow is zero.

| Month | SEC flow | External estimate | Absolute percentage difference | Direction agrees? |
| --- | ---: | ---: | ---: | --- |
| 2026-06 | 0.00 | 0.00 | N/A (both zero) | Yes |
| 2026-07 | -385.64 | -388.60 | 0.77% | Yes |
| 2026-08 | 195.16 | 194.00 | 0.59% | Yes |

The separately published market-price estimates agree in direction and are within 1% for both nonzero months; both sources report zero in June.

## Additional evidence

I couldn't locate a news article with a directly comparable figure for these three complete calendar months. The alternate publication is a market-price-based estimate, not a separate regulatory report.

## Sources and data use

The cross-source-validation.csv file records the three comparisons, original SEC sales and redemptions, and links to each filing and the external estimate. The checks are dated 21 December 2026. The primary N-PORT and combined flows have not been changed.

The CompaniesMarketCap figures are limited numerical observations for validation commentary, with attribution. [Its terms](https://companiesmarketcap.com/terms-of-service/) permit attributed editorial use, but other reuse may require permission. No complete secondary dataset or article text is reproduced.
