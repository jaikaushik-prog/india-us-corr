# EWT — three-month validation

I selected June, July and August 2026, the latest three calendar months for which all four ETF datasets have reported N-PORT values. This is a small cross-check, not validation of every historical month.

I reread Item B.6 in the original SEC filings and recalculated net flows as sales minus redemptions, excluding reinvestments. All three amounts matched the saved N-PORT CSV exactly.

I then compared the same months with the publicly displayed estimates from [CompaniesMarketCap](https://companiesmarketcap.com/ishares-msci-taiwan-etf/fund-flows/), which uses changes in shares outstanding and closing market prices (Sparcero data), rather than extracting reported sales and redemptions from N-PORT. Market price rather than NAV and differences in reporting conventions can affect the comparison; underlying input suppliers may overlap. These are external estimates, not independent regulatory measurements.

## Results

All monetary figures are in USD millions. The percentage difference is the absolute difference divided by the absolute SEC flow, multiplied by 100. The percentage is not defined when SEC flow is zero.

| Month | SEC flow | External estimate | Absolute percentage difference | Direction agrees? |
| --- | ---: | ---: | ---: | --- |
| 2026-06 | -246.30 | -248.60 | 0.93% | Yes |
| 2026-07 | 443.60 | 474.50 | 6.97% | Yes |
| 2026-08 | 87.48 | 81.38 | 6.97% | Yes |

All three agree in direction. The relative differences are approximately 0.93%, 6.97% and 6.97%.

## Additional evidence

I couldn't locate directly comparable full-calendar-month news figures for the three observations. The market-price estimates provide a separate corroboration, not an exact confirmation.

## Sources and data use

The cross-source-validation.csv file records the three comparisons, original SEC sales and redemptions, and links to each filing and the external estimate. The checks are dated 21 December 2026. The primary N-PORT and combined flows have not been changed.

The CompaniesMarketCap figures are limited numerical observations for validation commentary, with attribution. [Its terms](https://companiesmarketcap.com/terms-of-service/) permit attributed editorial use, but other reuse may require permission. No complete secondary dataset or article text is reproduced.
