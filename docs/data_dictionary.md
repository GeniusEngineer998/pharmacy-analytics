# Data Dictionary — Pharmacy Chain Analytics

**Author:** Mahmoud · All data is **synthetic** (fictional pharmacy chain, 2025).
Currency: USD. Revenue is net of discounts; returned lines have revenue/COGS = 0.

## data/raw/branches.csv
| Column | Description |
|---|---|
| branch_id | Branch code (BR01–BR06) |
| branch_name / area | Fictional branch name and Cairo area |
| traffic_multiplier | Relative footfall vs chain average |
| monthly_opex_usd | Fixed monthly operating expenses (rent, salaries, utilities) |
| opened_date | Branch opening date |

## data/raw/products.csv
| Column | Description |
|---|---|
| sku | Product code (SKU0001–SKU0122) |
| product_name | Invented brand name + strength/form |
| category | One of 7 categories |
| supplier_id | Primary supplier |
| list_price_usd / unit_cost_usd | Shelf price and purchase cost per unit |
| shelf_life_months | Product shelf life |
| target_cover_days | Inventory cover target used in generation |
| demand_weight | Relative demand weight inside the category |

## data/raw/staff.csv
| Column | Description |
|---|---|
| staff_id / staff_name | Fictional staff member |
| role | Senior Pharmacist / Pharmacist / Pharmacy Assistant |
| branch_id | Home branch |
| hire_year | Year joined |
| skill_factor | Basket-size uplift factor used in generation |

## data/raw/suppliers.csv
| Column | Description |
|---|---|
| supplier_id / supplier_name | Fictional supplier |
| mean_lead_days / lead_sd_days | Lead-time distribution parameters |
| reliability | Mean fill-rate parameter |

## data/raw/sales_lines.csv (one row per basket line)
| Column | Description |
|---|---|
| transaction_id | Basket ID |
| timestamp | Basket date-time |
| branch_id / staff_id | Branch and serving pharmacist |
| customer_id | Identified customer (blank if anonymous) |
| sku / category | Product sold |
| quantity | Units |
| unit_price_usd | List price |
| gross_amount_usd | quantity × list price |
| discount_rate | Discount fraction applied |
| net_amount_usd | Amount after discount |
| cost_amount_usd | quantity × unit cost |
| returned | 1 if the line was returned |
| payment_method | Cash / Card / Mobile Wallet |
| loyalty_member | 1 if loyalty discount applied |
| revenue_usd / cogs_usd / gross_profit_usd | Net of returns (0 if returned) |

## data/raw/inventory_monthly.csv (one row per month × branch × SKU)
| Column | Description |
|---|---|
| month | YYYY-MM |
| units_sold | Units sold that month (net of returns) |
| closing_stock_units | Month-end stock |
| reorder_point_units | Reorder threshold |
| stockout_days | Days out of stock that month |
| near_expiry_units / near_expiry_value_usd | Stock within 90 days of expiry (at cost) |
| expired_writeoff_units / writeoff_value_usd | Expired stock written off (at cost) |
| stock_value_usd | Closing stock value at cost |

## data/raw/purchase_orders.csv
| Column | Description |
|---|---|
| po_id / branch_id / supplier_id | Order identifiers |
| order_date / delivery_date | Order and delivery dates |
| promised_lead_days / actual_lead_days | Lead times |
| on_time | 1 if delivered within promised + 1 day |
| fill_rate | Fraction of ordered units delivered |
| order_value_usd | Order value |

## data/processed/
`monthly_kpis`, `branch_summary`, `category_summary`, `product_summary`,
`staff_summary`, `hourly_summary`, `weekday_summary`, `inventory_summary`,
`inventory_by_category`, `supplier_summary`, `dashboard_cube`
(month × branch × category) and `kpis.json` (headline figures used everywhere).
