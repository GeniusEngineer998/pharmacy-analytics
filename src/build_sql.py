"""Build the populated SQLite database (pharmacy.db) from the raw CSVs."""
import os
import sqlite3
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
DB = os.path.join(ROOT, "pharmacy.db")
TABLES = ["branches", "suppliers", "products", "staff",
          "sales_lines", "inventory_monthly", "purchase_orders"]


def main():
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    with open(os.path.join(ROOT, "sql", "schema.sql")) as f:
        con.executescript(f.read())
    for t in TABLES:
        df = pd.read_csv(os.path.join(RAW, f"{t}.csv"))
        df.to_sql(t, con, if_exists="append", index=False)
        print(t, len(df))
    con.commit()
    # Smoke-test the 12 analytical queries
    sql = open(os.path.join(ROOT, "sql", "queries.sql")).read()
    statements = [s.strip() for s in sql.split(";") if "SELECT" in s.upper()]
    for i, stmt in enumerate(statements, 1):
        rows = con.execute(stmt).fetchall()
        print(f"Q{i}: {len(rows)} rows, first={rows[0] if rows else None}")
    con.close()
    print(DB, os.path.getsize(DB))


if __name__ == "__main__":
    main()
