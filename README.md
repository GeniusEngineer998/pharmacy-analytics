# Pharmacy Chain Analytics

**Author:** Mahmoud

> **Synthetic data:** this project uses realistic synthetic data generated for a
> **fictional** 6-branch pharmacy chain. No real pharmacy, product, customer or
> employee is represented.

A complete data-analysis project on one year (2025) of pharmacy-chain operations:
sales and profitability by branch, category and product; peak hours/days/months and
growth; pharmacist performance; inventory stockouts, near-expiry stock and expiry
write-offs; and supplier lead-time reliability.

## Headline results (2025, synthetic)

- **156,791 transactions**, 454,876 units, 122 SKUs,
  6 branches, 24 pharmacists
- Revenue **$6,507,510**, gross margin **27.9%**,
  net profit **$345,270** (5.3% net margin)
- Average basket **$41.50** · repeat customers **57.1%**
- Growth **+10.5% H2 vs H1** · peak hour **20:00** ·
  peak month **December**
- Best branch **New Cairo** (+7.2% net);
  loss-making **Zamalek** (-2.9% net)
- Stockouts in **9.1%** of SKU-branch-months; expiry write-offs
  **$41,162** (0.63% of revenue)
- Supplier on-time **84.2%**, average lead time
  **4.5 days**, fill rate **94.0%**

## Live dashboard

https://geniusengineer998.github.io/pharmacy-analytics/

## What's inside

| Path | Contents |
|---|---|
| `dashboard/index.html` | Interactive offline dashboard (branch/month/category filters) |
| `data/raw/` | Synthetic raw data: sales lines, inventory, purchase orders, reference tables |
| `data/processed/` | Summary tables + `kpis.json` (single source of headline figures) |
| `src/` | Python/Pandas pipeline: generate, analyse, charts, Excel, dashboard, SQL, Power BI, report |
| `excel/pharmacy_analytics.xlsx` | Workbook with live-formula KPIs and charts |
| `sql/` | `schema.sql` + 12 analytical `queries.sql`; populated SQLite DB at `pharmacy.db` |
| `powerbi/` | Power BI-ready star schema, DAX measures, Power Query, theme (no binary .pbix) |
| `reports/` | Detailed English report (Markdown + PDF), 7 charts, LinkedIn post (Arabic + English) |
| `docs/` | Methodology and data dictionary |
| `notebooks/` | Exploratory analysis notebook |

## Run it

```bash
pip install -r requirements.txt
python run_all.py
```

Everything is regenerated deterministically from the fixed seed in
`src/generate_data.py`. The largest generated files (`data/raw/sales_lines.csv`,
`powerbi/fact_sales.csv`, `pharmacy.db`, the Excel workbook, PDF report and
chart PNGs) are not stored in this repository because of their size; running
`python run_all.py` recreates all of them locally.

## Tools

Python · Pandas · NumPy · Matplotlib · openpyxl · SQL (SQLite) · Excel · Power BI (model package)
