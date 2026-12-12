-- Pharmacy Chain Analytics — 12 analytical queries (SQLite)
-- All data is SYNTHETIC (fictional pharmacy chain, 2025). Author: Mahmoud
-- Revenue = net of discounts, returned lines excluded via revenue_usd = 0.

-- Q1. Headline KPIs for the year
SELECT COUNT(DISTINCT transaction_id) AS transactions,
       SUM(CASE WHEN returned = 0 THEN quantity ELSE 0 END) AS units_sold,
       ROUND(SUM(revenue_usd), 2) AS revenue_usd,
       ROUND(SUM(gross_profit_usd), 2) AS gross_profit_usd,
       ROUND(100.0 * SUM(gross_profit_usd) / SUM(revenue_usd), 2) AS gross_margin_pct,
       ROUND(SUM(revenue_usd) / COUNT(DISTINCT transaction_id), 2) AS avg_basket_usd
FROM sales_lines;

-- Q2. Monthly revenue, profit and month-on-month growth
WITH m AS (
  SELECT substr(timestamp, 1, 7) AS month,
         SUM(revenue_usd) AS revenue, SUM(gross_profit_usd) AS profit
  FROM sales_lines GROUP BY month
)
SELECT month, ROUND(revenue, 2) AS revenue_usd, ROUND(profit, 2) AS gross_profit_usd,
       ROUND(100.0 * (revenue / LAG(revenue) OVER (ORDER BY month) - 1), 2) AS growth_mom_pct
FROM m ORDER BY month;

-- Q3. Branch P&L: revenue, gross profit, opex, write-offs, net profit
SELECT b.branch_name,
       ROUND(SUM(s.revenue_usd), 2) AS revenue_usd,
       ROUND(SUM(s.gross_profit_usd), 2) AS gross_profit_usd,
       b.monthly_opex_usd * 12 AS annual_opex_usd,
       ROUND((SELECT SUM(writeoff_value_usd) FROM inventory_monthly i
              WHERE i.branch_id = b.branch_id), 2) AS writeoff_usd,
       ROUND(SUM(s.gross_profit_usd) - b.monthly_opex_usd * 12
             - (SELECT SUM(writeoff_value_usd) FROM inventory_monthly i
                WHERE i.branch_id = b.branch_id), 2) AS net_profit_usd
FROM sales_lines s JOIN branches b ON b.branch_id = s.branch_id
GROUP BY b.branch_id ORDER BY net_profit_usd DESC;

-- Q4. Category revenue share and gross margin
SELECT category,
       ROUND(SUM(revenue_usd), 2) AS revenue_usd,
       ROUND(100.0 * SUM(revenue_usd) / (SELECT SUM(revenue_usd) FROM sales_lines), 2) AS share_pct,
       ROUND(100.0 * SUM(gross_profit_usd) / SUM(revenue_usd), 2) AS gross_margin_pct
FROM sales_lines GROUP BY category ORDER BY revenue_usd DESC;

-- Q5. Top 20 products by revenue
SELECT p.sku, p.product_name, p.category,
       SUM(s.quantity) AS units,
       ROUND(SUM(s.revenue_usd), 2) AS revenue_usd,
       ROUND(100.0 * SUM(s.gross_profit_usd) / SUM(s.revenue_usd), 2) AS margin_pct
FROM sales_lines s JOIN products p ON p.sku = s.sku
GROUP BY p.sku ORDER BY revenue_usd DESC LIMIT 20;

-- Q6. Peak hours: revenue and transactions by hour
SELECT CAST(substr(timestamp, 12, 2) AS INTEGER) AS hour,
       COUNT(DISTINCT transaction_id) AS transactions,
       ROUND(SUM(revenue_usd), 2) AS revenue_usd
FROM sales_lines GROUP BY hour ORDER BY hour;

-- Q7. Weekday pattern (0 = Sunday in SQLite strftime %w)
SELECT CASE strftime('%w', timestamp)
         WHEN '0' THEN 'Sunday' WHEN '1' THEN 'Monday' WHEN '2' THEN 'Tuesday'
         WHEN '3' THEN 'Wednesday' WHEN '4' THEN 'Thursday' WHEN '5' THEN 'Friday'
         ELSE 'Saturday' END AS weekday,
       COUNT(DISTINCT transaction_id) AS transactions,
       ROUND(SUM(revenue_usd), 2) AS revenue_usd,
       ROUND(SUM(revenue_usd) / COUNT(DISTINCT transaction_id), 2) AS avg_basket_usd
FROM sales_lines GROUP BY weekday
ORDER BY CASE weekday WHEN 'Monday' THEN 1 WHEN 'Tuesday' THEN 2 WHEN 'Wednesday' THEN 3
         WHEN 'Thursday' THEN 4 WHEN 'Friday' THEN 5 WHEN 'Saturday' THEN 6 ELSE 7 END;

-- Q8. Pharmacist performance (revenue, basket, discount and return rates)
SELECT st.staff_name, st.role, b.branch_name,
       COUNT(DISTINCT s.transaction_id) AS transactions,
       ROUND(SUM(s.revenue_usd), 2) AS revenue_usd,
       ROUND(SUM(s.revenue_usd) / COUNT(DISTINCT s.transaction_id), 2) AS avg_basket_usd,
       ROUND(100.0 * SUM(s.gross_amount_usd - s.net_amount_usd) / SUM(s.gross_amount_usd), 2) AS discount_rate_pct,
       ROUND(100.0 * AVG(s.returned), 2) AS return_rate_pct
FROM sales_lines s
JOIN staff st ON st.staff_id = s.staff_id
JOIN branches b ON b.branch_id = s.branch_id
GROUP BY st.staff_id ORDER BY revenue_usd DESC;

-- Q9. Repeat customers: identified customers by visit frequency band
WITH cust AS (
  SELECT customer_id, COUNT(DISTINCT transaction_id) AS visits
  FROM sales_lines WHERE customer_id IS NOT NULL AND customer_id <> ''
  GROUP BY customer_id
)
SELECT CASE WHEN visits = 1 THEN '1 visit' WHEN visits BETWEEN 2 AND 4 THEN '2-4 visits'
            WHEN visits BETWEEN 5 AND 9 THEN '5-9 visits' ELSE '10+ visits' END AS band,
       COUNT(*) AS customers
FROM cust GROUP BY band;

-- Q10. Stockouts and expiry write-offs by branch and category
SELECT b.branch_name, i.category,
       SUM(i.stockout_days) AS stockout_sku_days,
       ROUND(100.0 * AVG(i.stockout_days > 0), 1) AS stockout_sku_month_pct,
       ROUND(SUM(i.writeoff_value_usd), 2) AS writeoff_usd
FROM inventory_monthly i JOIN branches b ON b.branch_id = i.branch_id
GROUP BY b.branch_id, i.category
ORDER BY stockout_sku_days DESC;

-- Q11. Near-expiry exposure at December 2025 (top 20 branch-SKUs)
SELECT b.branch_name, p.product_name, i.category,
       i.closing_stock_units, i.near_expiry_units,
       ROUND(i.near_expiry_value_usd, 2) AS near_expiry_value_usd
FROM inventory_monthly i
JOIN branches b ON b.branch_id = i.branch_id
JOIN products p ON p.sku = i.sku
WHERE i.month = '2025-12'
ORDER BY i.near_expiry_value_usd DESC LIMIT 20;

-- Q12. Supplier performance: lead time, on-time %, fill rate
SELECT sup.supplier_name,
       COUNT(*) AS orders,
       ROUND(AVG(po.actual_lead_days), 2) AS avg_lead_days,
       ROUND(100.0 * AVG(po.on_time), 1) AS on_time_pct,
       ROUND(100.0 * AVG(po.fill_rate), 1) AS avg_fill_rate_pct,
       ROUND(SUM(po.order_value_usd), 2) AS order_value_usd
FROM purchase_orders po JOIN suppliers sup ON sup.supplier_id = po.supplier_id
GROUP BY sup.supplier_id ORDER BY on_time_pct DESC;
