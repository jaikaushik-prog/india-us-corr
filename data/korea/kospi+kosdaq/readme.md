# KOSPI + KOSDAQ flows

This folder contains monthly foreign investor net purchases of listed Korean equities (KOSPI and KOSDAQ), from January 2015 to November 2026. The underlying figures are published by the Financial Supervisory Service (FSS) on a settlement-date basis. This is the primary Korea series. The KOSPI-only, trade-date series is in the sibling [kospi folder](../kospi/readme.md).

I couldn't locate a complete historical archive of the FSS monthly releases. I found institutional copies for 100 months (95 through KDI), and used news reports quoting the FSS for the remaining months. I subsequently collected news figures for the institutional months as well to validate the data. Unlike the ETF issuer-derived series, neither of these series is a mathematical estimate.

## What each file does

1. **korea-institutions.csv:** FSS figures from institutional publications. There are 100 observations and 43 blank months, mainly from 2015–2019, when I could not locate suitable institutional copies of the releases. April 2021 is the only gap from 2020 onwards.
2. **korea-news.csv:** FSS figures quoted by news publications. This covers all 143 months (January 2015–November 2026), with no gaps.
3. **korea-best.csv:** A combination of the two, using institutional figures wherever available and news figures for the 43 institutional gaps. This covers all 143 months without gaps. The overlapping figures have not been added together.
4. **sources/:** Contains the four source CSVs described below, including the links used for each observation.
5. **validation/:** Contains the monthly cross-source comparison for all 100 overlapping months and a short explanation of the results.

All three main flow CSVs use the requested format: `date,market,net_flow,unit`. Values are in KRW (not billions of KRW), with dates at the end of each month, oldest first. A positive number indicates net purchases and a negative number indicates net sales. Blank cells mean data was not located in that source, not zero flow.

### Institutional gaps
2015: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov; 2016: Jan, Feb, Mar, Apr, May, Jul, Aug, Sep, Oct, Nov; 2017: Jan, Feb, Mar, Apr, Jun, Jul, Sep, Oct, Dec; 2018: Jan, Mar, Apr, May, Jul, Aug, Nov; 2019: Jan, Apr, Jun, Jul, Sep; 2021: Apr.

## Validation

I compared the news figures with the institutional figures over all 100 overlapping months. **All 100 agreed at their published precision.** Of these, **98** agreed at the reported figure and **2** agreed at rounded precision (December 2015 and June 2016). No discrepancies were observed in the overlapping values.

December 2015, February 2016 and June 2016 are reported to the nearest KRW 100 billion in the combined series. The source files flag these months.

This compares two publication routes carrying figures from the FSS; the news reports are not independently calculated flow estimates. It helps check transcription and collection, rather than independently verify the FSS's underlying calculation.

## Sources

- **sources/fss-kdi.csv:** 95 observations from the [Korea Development Institute](https://eiec.kdi.re.kr/) archive of FSS releases.
- **sources/fss-other-institutions.csv:** 5 observations from the Korea Chamber of Commerce and Industry, Hwaseong Chamber of Commerce, Gangwon government and Korea Institute of Finance. These are institutional copies or summaries of FSS figures.
- **sources/fss-news.csv:** 143 FSS observations from news publications; each row links to its article and identifies the publisher.
- **sources/ecos-kospi.csv:** A supplementary series of 142 monthly observations (January 2015–October 2026) from the [Bank of Korea ECOS](https://ecos.bok.or.kr/#/SearchStat), table 901Y055. It covers KOSPI only and is based on trade dates rather than settlement dates, so I did not combine it with the FSS figures or use it for exact-match validation. The dedicated [kospi folder](../kospi/readme.md) contains the prepared version of this supplementary series.

These figures describe foreign investors' net stock purchases on Korean exchanges. They do not by themselves establish whether capital left or entered Korea, or where any sale proceeds were subsequently invested.

## Data use

I have collected only the factual numerical observations reported by the FSS through institutional publications and news reports, with source references, for non-commercial research. No original article text, photographs or charts are reproduced. This use is based on the factual-reporting and fair-use principles in the Korean Copyright Act (Articles 7(5) and 35-5). I couldn't conclusively confirm redistribution permissions for all sources.
