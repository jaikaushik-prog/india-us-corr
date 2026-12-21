# KOSPI-only flows

This folder contains monthly foreign investor net purchases on the KOSPI market only. Unlike the FSS series in the sibling [kospi+kosdaq folder](../kospi+kosdaq/readme.md), it excludes KOSDAQ and uses the exchange trade date rather than the settlement date.

I could find official monthly data from January 2015 to October 2026 through the Bank of Korea's Economic Statistics System (ECOS), table 901Y055. I couldn't locate the official monthly figure for November 2026, so that month is left blank. No estimate or news-based gap fill has been used.

## What each file does

1. **kospi-ecos.csv:** Official monthly foreign net purchases from ECOS, with 142 observations. The separate other-foreign category is excluded. November 2026 is blank.
2. **kospi-best.csv:** The same series as kospi-ecos.csv, retained as the final flow file.
3. **sources/ecos-kospi.csv:** Source observations from [ECOS](https://ecos.bok.or.kr/#/SearchStat), table 901Y055, including gross purchases, sales and net purchases.

## Validation

I validated this series against KRX-sourced figures published by JONBUR for 24 overlapping months and a published calculation using daily ECOS data for 10 overlapping months. All agreed at their respective published precision. I couldn't include the secondary validation datasets here because I couldn't confirm their redistribution permissions.

## Data use

The [ECOS statistical information usage guidelines](https://ecos.bok.or.kr/) permit attributed non-commercial use of statistics compiled by other institutions. This dataset is prepared for non-commercial research.

Source: Bank of Korea ECOS, table 901Y055 (Korea Exchange investor trading statistics).

The two Korea series should not be added together or treated as interchangeable.
