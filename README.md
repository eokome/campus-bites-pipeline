# Campus Bites Pipeline

Local Postgres database for the Campus Bites food delivery dataset (~1,132 orders).

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (includes Docker Compose)

## Quick Start

```bash
# 1. Clone the repo
git clone <repo-url>
cd campus-bites-pipeline

# 2. Start the database
docker compose up -d

# 3. Connect and query
docker exec -it campus_bites_db psql -U student -d campus_bites
```

The first startup automatically creates the `orders` table and loads the CSV. This takes a few seconds — if you connect immediately and the table is empty, wait a moment and reconnect.

## Connection Details

| Setting  | Value         |
|----------|---------------|
| Host     | `localhost`   |
| Port     | `5432`        |
| Database | `campus_bites`|
| User     | `student`     |
| Password | `student123`  |

## Connecting with a GUI Client

Use any Postgres client (TablePlus, DBeaver, pgAdmin, DataGrip) with the connection details above.

## Schema

| Column               | Type      | Notes                              |
|----------------------|-----------|------------------------------------|
| `order_id`           | integer   | Primary key                        |
| `order_date`         | date      |                                    |
| `order_time`         | time      |                                    |
| `customer_segment`   | text      | e.g. `Grad Student`, `Off-Campus`  |
| `order_value`        | numeric   | Dollar amount                      |
| `cuisine_type`       | text      | e.g. `Asian`, `Indian`, `Breakfast`|
| `delivery_time_mins` | integer   |                                    |
| `promo_code_used`    | boolean   | `true` / `false`                   |
| `is_reorder`         | boolean   | `true` / `false`                   |

## Example Queries

```sql
-- Row count
SELECT COUNT(*) FROM orders;

-- Average order value by cuisine, highest first
SELECT cuisine_type, ROUND(AVG(order_value), 2) AS avg_value
FROM orders
GROUP BY cuisine_type
ORDER BY avg_value DESC;

-- Does using a promo code affect order value?
SELECT promo_code_used, ROUND(AVG(order_value), 2) AS avg_value
FROM orders
GROUP BY promo_code_used;

-- Busiest 10 days by number of orders
SELECT order_date, COUNT(*) AS num_orders
FROM orders
GROUP BY order_date
ORDER BY num_orders DESC
LIMIT 10;

-- Reorder rate by customer segment
SELECT customer_segment,
       ROUND(100.0 * SUM(is_reorder::int) / COUNT(*), 1) AS reorder_pct
FROM orders
GROUP BY customer_segment
ORDER BY reorder_pct DESC;
```

## Useful Commands

```bash
# Stop the database (data is preserved)
docker compose down

# Stop and delete all data (fresh start)
docker compose down -v

# View logs
docker compose logs db
```

## Resetting the Database

If you need to reload the data from scratch:

```bash
docker compose down -v   # deletes the named volume
docker compose up -d     # re-runs init.sql on a fresh volume
```
