from pathlib import Path
import duckdb

# Locate the downloaded dataset
file = Path.home() / "Desktop" / "usa_used_cars_carscom_1_6m.parquet"

# Connect to DuckDB and read the dataset
db = duckdb.connect()
db.read_parquet(str(file)).create_view("cars")

# Check the total number of records
print("Total records")
db.sql("""
    SELECT COUNT(*) AS total_records
    FROM cars
""").show()

# Check when the listings were collected
print("Data collection dates")
db.sql("""
    SELECT
        MIN(first_seen_at) AS earliest_date,
        MAX(first_seen_at) AS latest_date,
        MAX(last_checked_at) AS last_checked
    FROM cars
""").show()

# Count records by collection year and stock type
print("Records by year and stock type")
db.sql("""
    SELECT
        YEAR(first_seen_at) AS collection_year,
        stock_type,
        COUNT(*) AS records
    FROM cars
    GROUP BY collection_year, stock_type
    ORDER BY collection_year, stock_type
""").show()

# Check missing and invalid values in 2026 used-car records
print("Data quality")
db.sql("""
    SELECT
        COUNT(*) AS total,
        COUNT(*) - COUNT(make) AS missing_make,
        COUNT(*) - COUNT(model) AS missing_model,
        COUNT(*) - COUNT(year) AS missing_year,
        COUNT(*) - COUNT(body_type) AS missing_body_type,
        COUNT(*) FILTER (
            WHERE price_usd IS NULL OR price_usd <= 0
        ) AS invalid_price,
        COUNT(*) FILTER (
            WHERE mileage_miles IS NULL OR mileage_miles < 0
        ) AS invalid_mileage
    FROM cars
    WHERE stock_type = 'Used'
        AND YEAR(first_seen_at) = 2026
""").show()

# Check available vehicle types
print("Body types")
db.sql("""
    SELECT
        body_type,
        COUNT(*) AS records
    FROM cars
    WHERE stock_type = 'Used'
        AND YEAR(first_seen_at) = 2026
    GROUP BY body_type
    ORDER BY records DESC
""").show()

# Preview the data
print("Sample records")
db.sql("""
    SELECT
        make,
        model,
        year,
        price_usd,
        mileage_miles,
        body_type
    FROM cars
    WHERE stock_type = 'Used'
        AND YEAR(first_seen_at) = 2026
    LIMIT 10
""").show()

db.close()