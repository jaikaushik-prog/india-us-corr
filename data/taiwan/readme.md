# Taiwan Stock Exchange (TWSE) flows — open government data

This folder contains monthly foreign investor net purchases on the Taiwan Stock Exchange (TWSE). The data is sourced from Taiwan's central bank (CBC) and covers January 2015 to August 2026. It includes foreign dealers and is reported in TWD, to the nearest TWD 100 million.

The desirable range is January 2015 to November 2026. I could find official openly licensed data for 140 of the 143 months. September, October and November 2026 are blank. **No attempt has been made to fill these three months using regression, interpolation, extrapolation or any other estimation method.** Blank values do not represent zero flow.

## What each file does

1. **taiwan-twse.csv:** Monthly TWSE net purchases by foreign investors.
2. **sources/:** `cbc-twse.csv` contains the figures from CBC annual reports (2015–2025) and the September 2026 quarterly bulletin (January–August 2026), with the source PDF link for each month. `fsc-t19.csv` contains the original government open-data export from Taiwan's Financial Supervisory Commission (FSC) for March–May 2026.

## Validation

The 140 CBC observations agree with the corresponding TWSE figures including foreign dealers within TWD 50 million (half the CBC reporting increment). The three FSC observations for March–May 2026 also agree with the CBC figures at the reported precision. These checks compare source-reported observations; the monthly flows are not mathematical estimates.

The data measures foreign investors' net securities purchases on TWSE, not necessarily cross-border remittances.

## Attribution and licence

- Central Bank of the Republic of China (Taiwan), 2015–2025 annual reports, table of centralized market indicators, and September 2026 quarterly bulletin, vol. 48 no. 3, table 8 ([source page](https://www.cbc.gov.tw/tw/cp-705-193119-766b8-1.html)). The [CBC Government Website Open Data Announcement](https://www.cbc.gov.tw/en/cp-958-40419-F8209-2.html) makes its publicly released website materials covered by copyright available under the Open Government Data License v1.0, subject to attribution and any specific third-party restrictions.
- Securities and Futures Bureau, Financial Supervisory Commission, [Centralized market institutional investor transactions t19](https://data.gov.tw/dataset/104035), release dated 2026-06-22.
- The open data is provided under the [Open Government Data License v1.0](https://data.gov.tw/en/license); use is subject to its conditions and attribution requirements. Changes: extraction of monthly net purchases, conversion of source units to TWD, and CSV formatting. No endorsement is implied.
