Trade Data ETL Pipeline
Overview

This project implements a simple Extract → Transform → Load (ETL) pipeline for processing trade data from a CSV source. The pipeline focuses on data quality validation, specifically identifying and separating invalid and missing values before loading clean records into the target table.

The goal of this project is to demonstrate practical ETL design, clear validation logic, and error handling suitable for a proof-of-concept or interview scenario.

Pipeline Structure
extract.py   → reads raw CSV data
transform.py → validates and cleans data, quarantines bad records
load.py      → loads clean data and error records into the database

Validation Strategy
Amount Validation

Invalid values: Non-null values that cannot be converted to numeric
(e.g. "abc", "N/A")

Missing values: Null or empty values

Invalid values are identified before numeric coercion to ensure the original bad value is preserved in the error table.

Trade Date Validation

Supports mixed date formats (e.g. YYYY-MM-DD, MM/DD/YYYY)

Invalid values: Non-null values that cannot be parsed as dates

Missing values: Null or empty values

Date parsing uses pd.to_datetime(..., format="mixed", errors="coerce").

Error Handling

Rows that fail validation are written to a separate error table (error_df), while valid rows continue through the pipeline.

Key characteristics:

Invalid and missing values are logged separately

Original raw values are preserved for debugging

Rows removed from the main dataset are not reprocessed

The same row may appear multiple times in the error table if it fails multiple validations (intentional for clarity in this POC)

Design Decisions

Validation is performed before type coercion to avoid losing invalid raw values.

Error handling is row-based for simplicity and transparency.

The pipeline prioritizes readability and correctness over full normalization.

This design is intended as a POC; in production, error aggregation or schema validation frameworks could be added.

Notes

The pipeline currently processes the full dataset in memory.

Chunked processing and schema enforcement can be added if scaling is required.

Table replacement is handled carefully to avoid partial loads.

Summary

This project demonstrates:

Practical Pandas-based ETL

Explicit invalid vs missing data handling

Safe numeric and datetime coercion

Clear separation of clean data and error records

It reflects real-world ETL decision-making while keeping the implementation simple and easy to reason about.