"""Build the Power BI-ready star-schema package (CSVs + DAX + Power Query).

This intentionally does NOT produce a binary .pbix file; powerbi/README.md
explains how to assemble the model in Power BI Desktop in ~10 minutes.
"""
import json
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
PB = os.path.join(ROOT, "powerbi")

DAX = """-- Pharmacy Chain Analytics — DAX measures (synthetic data, fictional chain)
-- Author: Mahmoud. Paste into Power BI Desktop after loading the star schema.

Revenue = SUM ( fact_sales[revenue_usd] )
Gross Profit = SUM ( fact_sales[gross_profit_usd] )
Gross Margin % = DIVIDE ( [Gross Profit], [Revenue] )
Transactions = DISTINCTCOUNT ( fact_sales[transaction_id] )
Units Sold = SUM ( fact_sales[quantity] )
Avg Basket = DIVIDE ( [Revenue], [Transactions] )
Discount Rate % =
    DIVIDE ( SUM ( fact_sales[gross_amount_usd] ) - SUM ( fact_sales[net_amount_usd] ),
             SUM ( fact_sales[gross_amount_usd] ) )
Return Rate % = DIVIDE ( SUM ( fact_sales[returned] ), COUNTROWS ( fact_sales ) )
Revenue LY =
    CALCULATE ( [Revenue], SAMEPERIODLASTYEAR ( dim_date[date] ) )
Revenue Growth % = DIVIDE ( [Revenue] - [Revenue LY], [Revenue LY] )
Revenue YTD = TOTALYTD ( [Revenue], dim_date[date] )
Stockout Days = SUM ( fact_inventory[stockout_days] )
Write-off Value = SUM ( fact_inventory[writeoff_value_usd] )
Near-Expiry Value = SUM ( fact_inventory[near_expiry_value_usd] )
Supplier On-Time % = AVERAGE ( fact_purchase_orders[on_time] )
Avg Lead Days = AVERAGE ( fact_purchase_orders[actual_lead_days] )
Avg Fill Rate % = AVERAGE ( fact_purchase_orders[fill_rate] )
"""

M_QUERY = """// Pharmacy Chain Analytics — Power Query (M) loaders
// In Power BI Desktop: Get Data > Text/CSV for each file in this folder,
// or paste each query below into a blank query and adjust the folder path.
// All data is SYNTHETIC (fictional pharmacy chain, 2025).

let
    Folder = "C:\\pharmacy-analytics\\powerbi\\",
    LoadCsv = (name as text) =>
        Csv.Document(File.Contents(Folder & name),
            [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.None])
in
    LoadCsv
"""

THEME = {
    "name": "Pharmacy Analytics",
    "dataColors": ["#0E7C7B", "#17365D", "#E8A33D", "#C0392B", "#5DA9A7",
                   "#2E5987", "#F2C572", "#7F8C8D"],
    "background": "#FFFFFF", "foreground": "#17365D", "tableAccent": "#0E7C7B",
}

README = """# Power BI Package — Pharmacy Chain Analytics

All data is **synthetic**, generated for a fictional 6-branch pharmacy chain
(2025). Author: Mahmoud.

This folder is a Power BI-ready model. It deliberately does **not** contain a
binary `.pbix` file — assembling it in Power BI Desktop takes about 10 minutes:

1. **Get Data → Text/CSV** and load every CSV in this folder
   (`fact_sales`, `fact_inventory`, `fact_purchase_orders`, `dim_date`,
   `dim_branch`, `dim_product`, `dim_staff`, `dim_supplier`).
   Alternatively paste the loader from `power_query.m` into blank queries.
2. **Model view — relationships** (single direction, dimension → fact):
   - `dim_date[date]` → `fact_sales[date]`
   - `dim_branch[branch_id]` → `fact_sales[branch_id]`, `fact_inventory[branch_id]`,
     `fact_purchase_orders[branch_id]`
   - `dim_product[sku]` → `fact_sales[sku]`, `fact_inventory[sku]`
   - `dim_staff[staff_id]` → `fact_sales[staff_id]`
   - `dim_supplier[supplier_id]` → `fact_purchase_orders[supplier_id]`,
     `dim_product[supplier_id]`
3. Mark `dim_date` as the date table (Table tools → Mark as date table).
4. Create the measures from `measures.dax` (Modeling → New measure).
5. Apply `theme.json` (View → Themes → Browse for themes).
6. Suggested pages:
   - **Overview** — KPI cards (Revenue, Gross Margin %, Avg Basket, Transactions),
     monthly revenue column chart, branch bar chart.
   - **Categories & Products** — category margin scatter, top-20 product table.
   - **Branches & Staff** — branch net-margin table, pharmacist leaderboard.
   - **Inventory & Suppliers** — stockout days by category, near-expiry table,
     supplier on-time % / lead-time table.
   - Slicers on every page: `dim_branch[branch_name]`, `dim_date[month_name]`,
     `dim_product[category]`.
"""


def main():
    os.makedirs(PB, exist_ok=True)
    sales = pd.read_csv(os.path.join(RAW, "sales_lines.csv"))
    sales["date"] = sales["timestamp"].str[:10]
    fact = sales[["transaction_id", "date", "branch_id", "staff_id", "customer_id",
                  "sku", "quantity", "gross_amount_usd", "net_amount_usd",
                  "discount_rate", "returned", "payment_method", "loyalty_member",
                  "revenue_usd", "gross_profit_usd"]]
    fact.to_csv(os.path.join(PB, "fact_sales.csv"), index=False)

    inv = pd.read_csv(os.path.join(RAW, "inventory_monthly.csv"))
    inv.to_csv(os.path.join(PB, "fact_inventory.csv"), index=False)
    pos = pd.read_csv(os.path.join(RAW, "purchase_orders.csv"))
    pos.to_csv(os.path.join(PB, "fact_purchase_orders.csv"), index=False)

    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    dim_date = pd.DataFrame({
        "date": dates.strftime("%Y-%m-%d"), "year": dates.year,
        "month": dates.month, "month_name": dates.strftime("%B"),
        "month_key": dates.strftime("%Y-%m"), "quarter": dates.quarter,
        "day": dates.day, "weekday": dates.day_name(),
        "is_weekend_fri_sat": dates.dayofweek.isin([4, 5]).astype(int),
    })
    dim_date.to_csv(os.path.join(PB, "dim_date.csv"), index=False)
    for name, dim in [("branches", "dim_branch"), ("products", "dim_product"),
                      ("staff", "dim_staff"), ("suppliers", "dim_supplier")]:
        pd.read_csv(os.path.join(RAW, f"{name}.csv")).to_csv(
            os.path.join(PB, f"{dim}.csv"), index=False)

    open(os.path.join(PB, "measures.dax"), "w").write(DAX)
    open(os.path.join(PB, "power_query.m"), "w").write(M_QUERY)
    json.dump(THEME, open(os.path.join(PB, "theme.json"), "w"), indent=2)
    open(os.path.join(PB, "README.md"), "w").write(README)
    print("powerbi package:", sorted(os.listdir(PB)))


if __name__ == "__main__":
    main()
