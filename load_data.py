"""Load data/campus_bites_orders.csv into PostgreSQL."""

import csv
import psycopg2

# Database connection parameters
DB = dict(host="localhost", port=5432, dbname="campus_bites", user="student", password="student123")

# Path to the source CSV file
CSV_PATH = "data/campus_bites_orders.csv"

# SQL to create the orders table if it doesn't already exist
CREATE_TABLE = """
CREATE TABLE IF NOT EXISTS orders (
    order_id           INTEGER PRIMARY KEY,
    order_date         DATE,
    order_time         TIME,
    customer_segment   TEXT,
    order_value        NUMERIC(10, 2),
    cuisine_type       TEXT,
    delivery_time_mins INTEGER,
    promo_code_used    BOOLEAN,
    is_reorder         BOOLEAN
);
"""

# SQL to insert a single row; skips duplicates based on order_id
INSERT_ROW = """
INSERT INTO orders VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
ON CONFLICT (order_id) DO NOTHING;
"""

def parse_bool(val):
    # Convert "Yes"/"No" strings from the CSV to Python booleans
    return val.strip().lower() == "yes"

def main():
    # Connect to the database and create a cursor
    conn = psycopg2.connect(**DB)
    cur = conn.cursor()

    # Create the orders table if it doesn't exist
    cur.execute(CREATE_TABLE)

    # Read the CSV and build a list of typed tuples ready for insertion
    with open(CSV_PATH, newline="") as f:
        reader = csv.DictReader(f)
        rows = [
            (
                int(r["order_id"]),
                r["order_date"],
                r["order_time"],
                r["customer_segment"],
                float(r["order_value"]),
                r["cuisine_type"],
                int(r["delivery_time_mins"]),
                parse_bool(r["promo_code_used"]),
                parse_bool(r["is_reorder"]),
            )
            for r in reader
        ]

    # Insert all rows in a single batch and commit the transaction
    cur.executemany(INSERT_ROW, rows)
    conn.commit()
    print(f"Loaded {len(rows)} rows into 'orders'.")

    # Clean up the cursor and connection
    cur.close()
    conn.close()

if __name__ == "__main__":
    main()
