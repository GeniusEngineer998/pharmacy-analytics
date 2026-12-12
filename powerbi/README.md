# Power BI Package — Pharmacy Chain Analytics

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
