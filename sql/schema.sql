-- Pharmacy Chain Analytics — SQLite schema
-- All data is SYNTHETIC, generated for a fictional 6-branch pharmacy chain (2025).
-- Author: Mahmoud

CREATE TABLE branches (
    branch_id TEXT PRIMARY KEY,
    branch_name TEXT NOT NULL,
    area TEXT,
    traffic_multiplier REAL,
    monthly_opex_usd REAL,
    opened_date TEXT
);

CREATE TABLE suppliers (
    supplier_id TEXT PRIMARY KEY,
    supplier_name TEXT NOT NULL,
    mean_lead_days REAL,
    lead_sd_days REAL,
    reliability REAL
);

CREATE TABLE products (
    sku TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    supplier_id TEXT REFERENCES suppliers(supplier_id),
    list_price_usd REAL,
    unit_cost_usd REAL,
    shelf_life_months INTEGER,
    target_cover_days INTEGER,
    demand_weight REAL
);

CREATE TABLE staff (
    staff_id TEXT PRIMARY KEY,
    staff_name TEXT NOT NULL,
    role TEXT,
    branch_id TEXT REFERENCES branches(branch_id),
    hire_year INTEGER,
    skill_factor REAL
);

CREATE TABLE sales_lines (
    transaction_id TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    branch_id TEXT REFERENCES branches(branch_id),
    staff_id TEXT REFERENCES staff(staff_id),
    customer_id TEXT,
    sku TEXT REFERENCES products(sku),
    category TEXT,
    quantity INTEGER,
    unit_price_usd REAL,
    gross_amount_usd REAL,
    discount_rate REAL,
    net_amount_usd REAL,
    cost_amount_usd REAL,
    returned INTEGER,
    payment_method TEXT,
    loyalty_member INTEGER,
    revenue_usd REAL,       -- 0 for returned lines
    cogs_usd REAL,          -- 0 for returned lines
    gross_profit_usd REAL
);

CREATE TABLE inventory_monthly (
    month TEXT NOT NULL,
    branch_id TEXT REFERENCES branches(branch_id),
    sku TEXT REFERENCES products(sku),
    category TEXT,
    units_sold INTEGER,
    closing_stock_units INTEGER,
    reorder_point_units INTEGER,
    stockout_days INTEGER,
    near_expiry_units INTEGER,
    expired_writeoff_units INTEGER,
    stock_value_usd REAL,
    near_expiry_value_usd REAL,
    writeoff_value_usd REAL,
    PRIMARY KEY (month, branch_id, sku)
);

CREATE TABLE purchase_orders (
    po_id TEXT PRIMARY KEY,
    branch_id TEXT REFERENCES branches(branch_id),
    supplier_id TEXT REFERENCES suppliers(supplier_id),
    order_date TEXT,
    promised_lead_days INTEGER,
    actual_lead_days INTEGER,
    delivery_date TEXT,
    on_time INTEGER,
    fill_rate REAL,
    order_value_usd REAL
);

CREATE INDEX idx_sales_branch ON sales_lines(branch_id);
CREATE INDEX idx_sales_sku ON sales_lines(sku);
