"""Compute processed summary tables and headline KPIs from the raw synthetic data.

Writes data/processed/*.csv and data/processed/kpis.json. Every downstream
deliverable (dashboard, Excel, report, README, LinkedIn post) reads these
outputs so the headline figures stay identical everywhere.
"""
import json
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
PROC = os.path.join(ROOT, "data", "processed")


def load():
    d = {name: pd.read_csv(os.path.join(RAW, f"{name}.csv"))
         for name in ["branches", "suppliers", "products", "staff",
                      "sales_lines", "inventory_monthly", "purchase_orders"]}
    s = d["sales_lines"]
    s["timestamp"] = pd.to_datetime(s["timestamp"])
    s["month"] = s["timestamp"].dt.to_period("M").astype(str)
    s["month_num"] = s["timestamp"].dt.month
    s["hour"] = s["timestamp"].dt.hour
    s["weekday"] = s["timestamp"].dt.day_name()
    return d


def agg(df, keys):
    g = df.groupby(keys).agg(
        transactions=("transaction_id", "nunique"),
        lines=("transaction_id", "size"),
        units=("quantity", "sum"),
        gross_sales_usd=("gross_amount_usd", "sum"),
        revenue_usd=("revenue_usd", "sum"),
        cogs_usd=("cogs_usd", "sum"),
        gross_profit_usd=("gross_profit_usd", "sum"),
        returns=("returned", "sum"),
    ).reset_index()
    g["gross_margin_pct"] = (100 * g.gross_profit_usd / g.revenue_usd).round(2)
    g["avg_basket_usd"] = (g.revenue_usd / g.transactions).round(2)
    g["discount_usd"] = (g.gross_sales_usd - df.groupby(keys)["net_amount_usd"].sum().values).round(2)
    for c in ["gross_sales_usd", "revenue_usd", "cogs_usd", "gross_profit_usd"]:
        g[c] = g[c].round(2)
    return g


def main():
    os.makedirs(PROC, exist_ok=True)
    d = load()
    s, branches, products, staff = d["sales_lines"], d["branches"], d["products"], d["staff"]
    inv, pos, suppliers = d["inventory_monthly"], d["purchase_orders"], d["suppliers"]

    monthly = agg(s, ["month"])
    monthly["revenue_growth_mom_pct"] = (100 * monthly.revenue_usd.pct_change()).round(2)
    monthly.to_csv(os.path.join(PROC, "monthly_kpis.csv"), index=False)

    branch = agg(s, ["branch_id"]).merge(
        branches[["branch_id", "branch_name", "area", "monthly_opex_usd"]], on="branch_id")
    branch["annual_opex_usd"] = branch.monthly_opex_usd * 12
    wo = inv.groupby("branch_id")["writeoff_value_usd"].sum().rename("writeoff_usd")
    branch = branch.merge(wo, on="branch_id")
    branch["net_profit_usd"] = (branch.gross_profit_usd - branch.annual_opex_usd
                                - branch.writeoff_usd).round(2)
    branch["net_margin_pct"] = (100 * branch.net_profit_usd / branch.revenue_usd).round(2)
    branch["revenue_share_pct"] = (100 * branch.revenue_usd / branch.revenue_usd.sum()).round(2)
    branch = branch.sort_values("revenue_usd", ascending=False)
    branch.to_csv(os.path.join(PROC, "branch_summary.csv"), index=False)

    category = agg(s, ["category"])
    category["revenue_share_pct"] = (100 * category.revenue_usd / category.revenue_usd.sum()).round(2)
    category = category.sort_values("revenue_usd", ascending=False)
    category.to_csv(os.path.join(PROC, "category_summary.csv"), index=False)

    product = agg(s, ["sku", "category"]).merge(
        products[["sku", "product_name", "list_price_usd", "unit_cost_usd"]], on="sku")
    product = product.sort_values("revenue_usd", ascending=False)
    product.to_csv(os.path.join(PROC, "product_summary.csv"), index=False)

    staff_sum = agg(s, ["staff_id", "branch_id"]).merge(
        staff[["staff_id", "staff_name", "role"]], on="staff_id")
    staff_sum["discount_rate_pct"] = (100 * staff_sum.discount_usd / staff_sum.gross_sales_usd).round(2)
    staff_sum["return_rate_pct"] = (100 * staff_sum.returns / staff_sum.lines).round(2)
    staff_sum["items_per_basket"] = (staff_sum.units / staff_sum.transactions).round(2)
    staff_sum = staff_sum.sort_values("revenue_usd", ascending=False)
    staff_sum.to_csv(os.path.join(PROC, "staff_summary.csv"), index=False)

    hourly = agg(s, ["hour"]).sort_values("hour")
    hourly.to_csv(os.path.join(PROC, "hourly_summary.csv"), index=False)
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weekday = agg(s, ["weekday"]).set_index("weekday").reindex(order).reset_index()
    weekday.to_csv(os.path.join(PROC, "weekday_summary.csv"), index=False)

    inv_sum = inv.groupby(["branch_id"]).agg(
        avg_stock_value_usd=("stock_value_usd", "mean"),
        stockout_days_total=("stockout_days", "sum"),
        stockout_sku_months=("stockout_days", lambda x: int((x > 0).sum())),
        sku_months=("stockout_days", "size"),
        near_expiry_value_dec_usd=("near_expiry_value_usd", "sum"),
        writeoff_value_usd=("writeoff_value_usd", "sum"),
        writeoff_units=("expired_writeoff_units", "sum"),
    ).reset_index()
    # near-expiry snapshot should be December only, fix:
    dec = inv[inv.month == "2025-12"].groupby("branch_id")["near_expiry_value_usd"].sum()
    inv_sum["near_expiry_value_dec_usd"] = inv_sum.branch_id.map(dec).round(2)
    inv_sum["avg_stock_value_usd"] = inv_sum.avg_stock_value_usd.round(2)
    inv_sum["stockout_rate_pct"] = (100 * inv_sum.stockout_sku_months / inv_sum.sku_months).round(2)
    inv_sum.to_csv(os.path.join(PROC, "inventory_summary.csv"), index=False)

    inv_cat = inv.groupby("category").agg(
        stockout_days=("stockout_days", "sum"),
        writeoff_value_usd=("writeoff_value_usd", "sum"),
        near_expiry_value_usd=("near_expiry_value_usd", "mean"),
    ).reset_index().round(2)
    inv_cat.to_csv(os.path.join(PROC, "inventory_by_category.csv"), index=False)

    sup = pos.groupby("supplier_id").agg(
        orders=("po_id", "count"), avg_lead_days=("actual_lead_days", "mean"),
        on_time_pct=("on_time", lambda x: round(100 * x.mean(), 1)),
        avg_fill_rate_pct=("fill_rate", lambda x: round(100 * x.mean(), 1)),
        order_value_usd=("order_value_usd", "sum"),
    ).reset_index().merge(suppliers[["supplier_id", "supplier_name"]], on="supplier_id")
    sup["avg_lead_days"] = sup.avg_lead_days.round(2)
    sup.to_csv(os.path.join(PROC, "supplier_summary.csv"), index=False)

    # Dashboard cube: month x branch x category
    cube = agg(s, ["month", "branch_id", "category"])
    cube.to_csv(os.path.join(PROC, "dashboard_cube.csv"), index=False)

    # ---- Headline KPIs ----
    revenue = float(s.revenue_usd.sum())
    gross_profit = float(s.gross_profit_usd.sum())
    opex = float(branches.monthly_opex_usd.sum() * 12)
    writeoff = float(inv.writeoff_value_usd.sum())
    net_profit = gross_profit - opex - writeoff
    baskets = int(s.transaction_id.nunique())
    identified = s[s.customer_id.notna() & (s.customer_id != "")]
    cust_baskets = identified.groupby("customer_id")["transaction_id"].nunique()
    repeat_customers = int((cust_baskets >= 2).sum())
    h1 = monthly.iloc[:6].revenue_usd.sum(); h2 = monthly.iloc[6:].revenue_usd.sum()
    q1 = monthly.iloc[:3].revenue_usd.sum(); q4 = monthly.iloc[9:].revenue_usd.sum()
    peak_hour = hourly.loc[hourly.revenue_usd.idxmax()]
    peak_month = monthly.loc[monthly.revenue_usd.idxmax()]
    best_branch = branch.loc[branch.net_margin_pct.idxmax()]
    worst_branch = branch.loc[branch.net_margin_pct.idxmin()]
    top_cat = category.iloc[0]
    best_margin_cat = category.loc[category.gross_margin_pct.idxmax()]
    top_product = product.iloc[0]
    top_pharmacist = staff_sum.iloc[0]
    dec_near_expiry = float(inv[inv.month == "2025-12"].near_expiry_value_usd.sum())
    kpis = {
        "year": 2025, "branches": int(len(branches)), "skus": int(len(products)),
        "categories": int(products.category.nunique()),
        "pharmacists": int((staff.role != "Pharmacy Assistant").sum()),
        "staff_total": int(len(staff)), "suppliers": int(len(suppliers)),
        "transactions": baskets, "sales_lines": int(len(s)),
        "units_sold": int(s.loc[s.returned == 0, "quantity"].sum()),
        "gross_sales_usd": round(float(s.gross_amount_usd.sum()), 2),
        "revenue_usd": round(revenue, 2),
        "gross_profit_usd": round(gross_profit, 2),
        "gross_margin_pct": round(100 * gross_profit / revenue, 2),
        "opex_usd": round(opex, 2), "writeoff_usd": round(writeoff, 2),
        "net_profit_usd": round(net_profit, 2),
        "net_margin_pct": round(100 * net_profit / revenue, 2),
        "avg_basket_usd": round(revenue / baskets, 2),
        "items_per_basket": round(float(s.loc[s.returned == 0, "quantity"].sum()) / baskets, 2),
        "discount_rate_pct": round(100 * float(s.gross_amount_usd.sum() - s.net_amount_usd.sum())
                                   / float(s.gross_amount_usd.sum()), 2),
        "return_rate_pct": round(100 * float(s.returned.mean()), 2),
        "identified_basket_share_pct": round(100 * identified.transaction_id.nunique() / baskets, 1),
        "unique_customers": int(len(cust_baskets)),
        "repeat_customer_pct": round(100 * repeat_customers / max(len(cust_baskets), 1), 1),
        "growth_h2_vs_h1_pct": round(100 * (h2 / h1 - 1), 1),
        "growth_q4_vs_q1_pct": round(100 * (q4 / q1 - 1), 1),
        "peak_hour": int(peak_hour.hour), "peak_hour_revenue_share_pct":
            round(100 * float(peak_hour.revenue_usd) / revenue, 1),
        "peak_month": str(peak_month.month),
        "best_branch": str(best_branch.branch_name),
        "best_branch_net_margin_pct": float(best_branch.net_margin_pct),
        "worst_branch": str(worst_branch.branch_name),
        "worst_branch_net_margin_pct": float(worst_branch.net_margin_pct),
        "top_category": str(top_cat.category),
        "top_category_share_pct": float(top_cat.revenue_share_pct),
        "best_margin_category": str(best_margin_cat.category),
        "best_margin_category_pct": float(best_margin_cat.gross_margin_pct),
        "top_product": str(top_product.product_name),
        "top_product_revenue_usd": float(top_product.revenue_usd),
        "top_pharmacist": str(top_pharmacist.staff_name),
        "top_pharmacist_revenue_usd": float(top_pharmacist.revenue_usd),
        "stockout_rate_pct": round(100 * float((inv.stockout_days > 0).mean()), 1),
        "stockout_days_total": int(inv.stockout_days.sum()),
        "avg_stock_value_usd": round(float(inv.groupby("month")["stock_value_usd"].sum().mean()), 2),
        "near_expiry_value_dec_usd": round(dec_near_expiry, 2),
        "writeoff_pct_revenue": round(100 * writeoff / revenue, 2),
        "supplier_on_time_pct": round(100 * float(pos.on_time.mean()), 1),
        "supplier_avg_lead_days": round(float(pos.actual_lead_days.mean()), 2),
        "supplier_fill_rate_pct": round(100 * float(pos.fill_rate.mean()), 1),
        "purchase_orders": int(len(pos)),
        "payment_mix": {k: round(100 * v, 1) for k, v in
                        s.drop_duplicates("transaction_id").payment_method
                        .value_counts(normalize=True).items()},
    }
    with open(os.path.join(PROC, "kpis.json"), "w") as f:
        json.dump(kpis, f, indent=2)
    print(json.dumps(kpis, indent=2))


if __name__ == "__main__":
    main()
