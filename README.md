# mini3-pipeline

A nightly AWS data pipeline that cleans raw itinerary data and makes it ready to query in Athena.

## What it does in 5 lines

It reads the raw itinerary files from s3://muchdata2026/raw/ as soon as they land.
It cleans them with the Day 10 rules, fixing nulls, duplicates, bad dates and bad prices.
It lands the result as dated parquet in clean/itinerary so each night has its own folder.
EventBridge triggers the Glue job every night at 11pm, so no one has to run it by hand.
Next morning Athena queries that clean data through the Glue Catalog, without moving the files.

## Architecture

S3 (raw) -> Glue (PySpark) -> S3 (clean, dated parquet) -> Glue Catalog -> Athena
EventBridge (11pm nightly) triggers the Glue job

## Tech Stack

- AWS S3
- AWS Glue (PySpark)
- AWS EventBridge
- AWS Glue Catalog
- Amazon Athena
- Parquet

## How the job works

1. Reads raw data from `s3://muchdata2026/raw/`
2. Applies Day 10 cleaning rules: drops duplicates, removes nulls in key columns, fixes invalid dates, fixes invalid prices
3. Writes clean data to `s3://muchdata2026/clean/itinerary/date=YYYY-MM-DD/`

## Validation

1. Row count check: source count == clean count
2. Data quality check: no nulls in `itinerary_id`, no duplicates

## Query it in Athena

SELECT * FROM itinerary_clean WHERE date = '2026-12-22' LIMIT 10;