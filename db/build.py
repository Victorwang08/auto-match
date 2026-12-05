from pathlib import Path
import duckdb

# Set file locations
folder = Path(__file__).parent
data_file = folder / "data" / "used_cars.parquet"
database_file = folder / "database.duckdb"

# Connect to the database
db = duckdb.connect(str(database_file))

# Read the cleaned dataset
db.read_parquet(str(data_file)).create_view("cars")

# Remove old tables before rebuilding
db.execute("DROP TABLE IF EXISTS listings")
db.execute("DROP TABLE IF EXISTS vehicle_models")

# Create the vehicle_models table
db.execute("""
    CREATE TABLE vehicle_models (
        model_id INTEGER PRIMARY KEY,
        make VARCHAR NOT NULL,
        model VARCHAR NOT NULL,
        UNIQUE(make, model)
    )
""")

# Assign a unique ID to each make and model
db.execute("""
    INSERT INTO vehicle_models
    SELECT
        ROW_NUMBER() OVER (ORDER BY make, model),
        make,
        model
    FROM (
        SELECT DISTINCT make, model
        FROM cars
    )
""")

# Check the number of vehicle models
print("Vehicle models")
db.sql("""
    SELECT COUNT(*) AS total_models
    FROM vehicle_models
""").show()

# Create the listings table
db.execute("""
    CREATE TABLE listings (
        listing_id VARCHAR PRIMARY KEY,
        model_id INTEGER NOT NULL
            REFERENCES vehicle_models(model_id),
        model_year BIGINT,
        price BIGINT,
        mileage BIGINT,
        body_type VARCHAR
    )
""")

# Count records before the join
print("Records before JOIN")
db.sql("""
    SELECT COUNT(*) AS records_before
    FROM cars
""").show()

# Match each listing with its vehicle model
db.execute("""
    INSERT INTO listings
    SELECT
        c.listing_id,
        v.model_id,
        c.model_year,
        c.price,
        c.mileage,
        c.body_type
    FROM cars AS c
    JOIN vehicle_models AS v
        ON c.make = v.make
        AND c.model = v.model
""")

# Check records after the join
print("Records after JOIN")
db.sql("""
    SELECT
        COUNT(*) AS records_after,
        COUNT(DISTINCT listing_id) AS unique_listings
    FROM listings
""").show()

# Verify that the two tables can be joined correctly
print("Final JOIN verification")
db.sql("""
    SELECT
        COUNT(*) AS matched_records,
        COUNT(DISTINCT l.listing_id) AS unique_listings
    FROM listings AS l
    JOIN vehicle_models AS v
        ON l.model_id = v.model_id
""").show()

# Preview the vehicle models
print("Vehicle models preview")
db.sql("""
    SELECT *
    FROM vehicle_models
    ORDER BY model_id
    LIMIT 5
""").show()

# Preview the listings
print("Listings preview")
db.sql("""
    SELECT *
    FROM listings
    LIMIT 5
""").show()

db.close()

print("Database created successfully.")