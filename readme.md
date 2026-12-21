# Capital Flows Research

This folder contains the monthly flow data I collected for INDA, EWT, EWY and SPY, along with foreign investor flows for Taiwan and South Korea.

Seeing that many backtests in the original report go back to 2015, I wanted to collect the data from January 2015 to November 2026 wherever possible.

## What each folder contains

| Folder | Description | Months available |
| --- | --- | ---: |
| [inda](data/inda/readme.md) | iShares MSCI India ETF | 143/143 |
| [ewt](data/ewt/readme.md) | iShares MSCI Taiwan ETF | 143/143 |
| [ewy](data/ewy/readme.md) | iShares MSCI South Korea ETF | 143/143 |
| [spy](data/spy/readme.md) | State Street SPDR S&P 500 ETF Trust | 143/143 |
| [korea](data/korea/readme.md) | Foreign investor flows on KOSPI + KOSDAQ, and separately KOSPI only | 143/143 and 142/143 respectively |
| [taiwan](data/taiwan/readme.md) | Foreign investor flows on the Taiwan Stock Exchange (TWSE) | 140/143 |

For the four ETFs, I could find reported flow data from SEC N-PORT filings going back to 2019. I estimated the remaining months using issuer-derived figures. I have kept the reported data and estimates separate, along with a combined file using reported data wherever available. The respective folders also contain quarterly data, error calculations, preparation scripts, sources and three-month cross-source validation.

For Korea and Taiwan, I used published foreign investor net purchases rather than mathematical estimates. The KOSPI-only series has a gap in November 2026, and the TWSE series has gaps in September, October and November 2026. I have not attempted to estimate these gaps.

The main flow CSVs have four columns: date, market, net_flow, and unit. ETF figures are in USD, Korea in KRW, and Taiwan in TWD. I have retained the respective source currencies.

## Sources and data use

I have documented my sources, methodology, validation results and known limitations in the individual READMEs. I have not included the original raw issuer NAV and shares outstanding datasets. I couldn't confirm whether it is permitted to use derived estimates or redistribute all secondary-source figures; this should be clarified before public redistribution.

The purpose of this submission is to compile the flow data. Whether these flows represent a rotation of the same capital between markets is a separate research question.
