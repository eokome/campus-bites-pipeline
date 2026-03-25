# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A local PostgreSQL data pipeline for a Campus Bites food delivery dataset (~1,131 orders). Docker runs the database; `load_data.py` creates the `orders` table and loads the CSV.

## Key Commands

```bash
# Start the database
docker compose up -d

# Load CSV data into the orders table (run after docker compose up)
source venv/bin/activate
python load_data.py

# Connect via psql
docker exec -it campus_bites_db psql -U student -d campus_bites

# Fresh database reset (wipes all data)
docker compose down -v && docker compose up -d && python load_data.py

# Stop database (preserves data)
docker compose down
```

## Architecture

There are no SQL init scripts — the `init/` directory was intentionally removed. `load_data.py` is solely responsible for table creation and data loading:

1. Connects to Postgres using hardcoded credentials (localhost:5432, db: `campus_bites`, user: `student`)
2. Creates the `orders` table if it doesn't exist
3. Reads `data/campus_bites_orders.csv`, converts `Yes`/`No` strings to booleans, and batch-inserts all rows via `executemany`
4. Uses `ON CONFLICT (order_id) DO NOTHING` — safe to run multiple times

## Database Connection

| Setting  | Value          |
|----------|----------------|
| Host     | `localhost`    |
| Port     | `5432`         |
| Database | `campus_bites` |
| User     | `student`      |
| Password | `student123`   |

## orders Table Schema

| Column               | Type         |
|----------------------|--------------|
| `order_id`           | INTEGER (PK) |
| `order_date`         | DATE         |
| `order_time`         | TIME         |
| `customer_segment`   | TEXT         |
| `order_value`        | NUMERIC      |
| `cuisine_type`       | TEXT         |
| `delivery_time_mins` | INTEGER      |
| `promo_code_used`    | BOOLEAN      |
| `is_reorder`         | BOOLEAN      |
