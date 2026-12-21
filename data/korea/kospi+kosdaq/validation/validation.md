# KOSPI + KOSDAQ cross-source validation

The two series report the same FSS statistic: foreign net purchases of KOSPI and KOSDAQ listed equities on a settlement basis. The institutional file was assembled from archive publications; the news file contains the previous press-based gap fills plus new article observations for the institutional months. Searches used reporting months and, for some difficult cases, the known reported amount. This is a cross-check against published values, not a blind independent estimate.

Every month present in both series is included in the comparison. The difference is news minus institution, in KRW. An exact match means equality at the precision reported in both sources, not certainty about the underlying unrounded values.

| Result | Months |
| --- | ---: |
| Overlapping months | 100 |
| Exact agreement at reported precision | 98 |
| Agreement at rounded precision | 2 |
| Different values | 0 |
| Total matches | 100 (100%) |

The rounded overlaps are December 2015 (-KRW 3.1 trillion) and June 2016 (+KRW 0.5 trillion). February 2016 (-KRW 0.2 trillion) is also rounded but has no institutional observation in this compilation. All three are flagged in the source CSVs. Do not interpret the 100% match rate as a confidence interval or as evidence of exact unrounded flows.

The 43 news-only months have no retained institutional copy. In a further search, a KDI page for August 2018 contained the same FSS value in its body, but its title and document metadata identified an unrelated ICT report. It was excluded from the institutional series rather than counting that ambiguous page as a clean validation source ([KDI page](https://eiec.kdi.re.kr/policy/materialView.do?num=180634)).

The ECOS source is deliberately excluded from the exact comparisons because its market coverage and date basis differ.

## Examples

| Month | Institution (KRW) | News (KRW) |
| --- | ---: | ---: |
| 2026-11 | -19,921,000,000,000 | -19,921,000,000,000 |
| 2025-09 | 6,068,000,000,000 | 6,068,000,000,000 |
| 2024-11 | -4,154,000,000,000 | -4,154,000,000,000 |

References to both publications for each month are provided in the CSV.
