Ontario's unemployment rate, never above Canada's before 2005, has been above it every month since May 2023, while Quebec's, above the national rate in nine months out of ten before 2020, has been below it since June 2020. In November 2026 Canada's rate was 6.4%, Ontario's 7.2% and Quebec's 5.3%. Unemployment, employment and participation rates and the labour force for Canada and its ten provinces, every month since January 1976, seasonally adjusted, from Statistics Canada's Labour Force Survey.

Updated monthly (see Upkeep).

## What stands out

- **Ontario and Quebec have swapped places.** In November 2026 Ontario's unemployment rate was 7.2% and Quebec's 5.3%, against 6.4% for Canada. Quebec's rate was above Canada's in nine months out of ten from 1976 to 2019.
- **The pandemic peak.** Canada's rate reached 14.2% in May 2020, the highest since 1976 (13.1% in December 1982 and 12.1% in November 1992 were the earlier peaks), and fell to a low of 4.8% in July 2022.
- **Newfoundland and Labrador has had the highest rate in all but seven months since 1976.** It reached 22.7% in September 1984 and was 9.1% in November 2026; Manitoba had the lowest, 4.6%.

## Data

### data/canada-unemployment-by-province.csv

One row per month (January 1976 onwards) and area (Canada and the ten provinces): unemployment, participation and employment rates (percent) and the labour force, employed and unemployed (thousands of people). All series are seasonally adjusted estimates for people aged 15 and over, all genders.

## Caveats

- **Survey estimates** with sampling error, especially for the smaller provinces (Prince Edward Island's labour force is about 100,000 people); month-to-month moves of a few tenths of a point are often within the margin of error.
- **Revised once a year**, early in the year, when Statistics Canada updates the seasonal adjustment; a refresh can change past rows. Statistics Canada warns that comparisons across 2006 may show a level shift.
- **Provinces only**: the territories are surveyed separately and are not in this table, so they are not in Canada's total either.
- **Definitions** follow the Labour Force Survey: unemployed people were without work, available, and had looked for work in the past four weeks (or were on temporary layoff or starting a job soon).

## Source and licence

Source: Statistics Canada, Table 14-10-0287-01, Labour force characteristics, monthly, seasonally adjusted and trend-cycle (https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410028701), full table download https://www150.statcan.gc.ca/n1/tbl/csv/14100287-eng.zip.

Licence: Statistics Canada Open Licence (https://www.statcan.gc.ca/en/terms-conditions/open-licence), which allows reuse including commercial use with attribution; recorded in datapackage.json under the closest allowlisted label, CC-BY-4.0. Credit: "Adapted from Statistics Canada, Table 14-10-0287-01. This does not constitute an endorsement by Statistics Canada of this product."

## Upkeep

Updated monthly: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the table (61 MB zipped) daily on the 5th to 14th of each month, around the Labour Force Survey release, rebuilds the CSV with `python3 scripts/build.py` (standard library only) and commits it after the data gate passes.
