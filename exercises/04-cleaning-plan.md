# Exercise 4  Data Quality Assessment and Cleaning Plan

For this exercise, I checked two datasets: CDC PLACES County Data and CMS Hospital General Information. Before starting the cleaning process, I looked at their structure, missing values, data types and duplicate records.

## 1. CDC Dataset

The CDC dataset contains 229,298 rows and 24 columns. All columns were initially stored as object type, and no duplicate rows were found.

During the inspection, I found 66 missing health estimates. The source explains that these values were suppressed because the population was less than 50. I also found 80 records with missing location names, which belong to national-level data rather than individual counties.

**My plan:**
- Convert columns to the correct data types.
- Keep suppressed estimates as missing values.
- Exclude national records from county-level analysis.
- Keep the original footnotes and check geographical information before making maps.

## 2. CMS Dataset

The CMS dataset contains 5,435 rows and 38 columns. All Facility IDs are unique, and no duplicate rows were found.

Some columns contain the text `Not Available` instead of numerical values. I also found missing values in several footnote columns and the birthing-friendly designation.

**My plan:**
- Convert numerical columns into appropriate data types.
- Treat `Not Available` as missing, not as zero.
- Keep valid zero values unchanged.
- Preserve footnotes and investigate code 29.
- Keep Facility IDs as text to avoid losing leading zeros.

## 3. General Cleaning Approach

I will keep both original datasets unchanged and perform cleaning on separate copies. I will check the data before and after each major step and record the changes.

The aim is to make the datasets suitable for analysis and visualisation without changing or inventing any original information.

**Current status:** Initial data inspection is complete. Cleaning has not started yet.
