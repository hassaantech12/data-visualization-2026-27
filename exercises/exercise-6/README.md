# Exercise 6 – Merge different datasets

## Aim
The aim of this exercise was to check whether the CDC county data and CMS hospital data could be combined using their geographic information.

## Data and method
The CDC dataset contains state abbreviations and county names. The CMS dataset contains state names and county/parish names. I standardised the state and county text by removing extra spaces and converting the values to uppercase.

I then compared the state-county combinations and used a left join so that all CDC county combinations remained in the merged dataset.

## Results
- CDC county/state combinations: 3,139
- CMS county/state combinations: 2,476
- Exact matching combinations: 2,368
- CDC combinations without an exact text match: 771
- Rows in the merged dataset: 3,139

The unmatched rows do not necessarily mean that a county has no hospital. Differences in county naming or geographic coverage may prevent an exact text match. CMS records are also not automatically a verified count of operating hospitals.

## Reproducibility
The Python script in this folder performs the matching, creates a left-joined dataset, and saves:
- `exercise6_county_merge.csv`
- `exercise6_merge_summary.csv`

Run the script after the `cdc_clean` and `cms_clean` dataframes have been created in the project notebook.
