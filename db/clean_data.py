from pathlib import Path
import duckdb

# Locate the original dataset
file = Path.home() / "Desktop" / "usa_used_cars_carscom_1_6m.parquet"

# Set the output location
output = Path(__file__).parent / "data" / "used_cars.parquet"

# Connect to DuckDB
db = duckdb.connect()

# Read the original dataset
db.read_parquet(str(file)).create_view("cars")

# Count the original records
print("Original records")
db.sql("""
    SELECT COUNT(*) AS total_records
    FROM cars
""").show()

# Keep used cars collected in 2026
db.sql("""
    CREATE VIEW used_cars AS
    SELECT *
    FROM cars
    WHERE stock_type = 'Used'
        AND YEAR(first_seen_at) = 2026
""")

# Check data quality before cleaning
print("Data quality before cleaning")
db.sql("""
    SELECT
        COUNT(*) AS used_records,
        COUNT(*) FILTER (
            WHERE price_usd IS NULL OR price_usd < 500
        ) AS invalid_price,
        COUNT(*) FILTER (
            WHERE mileage_miles IS NULL OR mileage_miles <= 0
        ) AS invalid_mileage,
        COUNT(*) FILTER (
            WHERE body_type IS NULL OR TRIM(body_type) = ''
        ) AS missing_body_type
    FROM used_cars
""").show()

# Remove invalid records and standardize text
db.sql("""
    CREATE VIEW clean_cars AS
    SELECT
        id AS listing_id,
        TRIM(make) AS make,
        TRIM(model) AS model,
        year AS model_year,
        price_usd AS price,
        mileage_miles AS mileage,
        COALESCE(
            NULLIF(TRIM(body_type), ''), 'Unknown'
        ) AS body_type
    FROM used_cars
    WHERE price_usd >= 500
        AND mileage_miles > 0
        AND TRIM(make) <> ''
        AND TRIM(model) <> ''
        AND year IS NOT NULL
""")

# Compare record counts before and after cleaning
print("Cleaning results")
db.sql("""
    SELECT
        (SELECT COUNT(*) FROM used_cars) AS before_cleaning,
        (SELECT COUNT(*) FROM clean_cars) AS after_cleaning,
        (SELECT COUNT(*) FROM used_cars)
        - (SELECT COUNT(*) FROM clean_cars) AS removed_records
""").show()

# Count unique vehicle models
print("Unique vehicle models")
db.sql("""
    SELECT COUNT(*) AS total_models
    FROM (
        SELECT DISTINCT make, model
        FROM clean_cars
    )
""").show()

# Save the cleaned dataset
db.sql("SELECT * FROM clean_cars").write_parquet(
    str(output),
    compression="zstd"
)

# Check the saved file
print("Saved records")
db.read_parquet(str(output)).aggregate(
    "COUNT(*) AS total_records"
).show()

print("File size in MB:", round(output.stat().st_size / 1000000, 2))

db.close()