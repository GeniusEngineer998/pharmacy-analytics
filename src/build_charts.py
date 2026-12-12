"""Build the 7 report figures (PNG) from processed summaries."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
FIG = os.path.join(ROOT, "reports", "figures")
TEAL, NAVY, AMBER, RED, GREY = "#0e7c7b", "#17365d", "#e8a33d", "#c0392b", "#7f8c8d"
plt.rcParams.update({"figure.dpi": 150, "font.size": 10, "axes.titlesize": 12,
                     "axes.titleweight": "bold", "axes.spines.top": False,
                     "axes.spines.right": False})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, name), bbox_inches="tight")
    plt.close(fig)
    print(name)


def main():
    os.makedirs(FIG, exist_ok=True)
    monthly = pd.read_csv(os.path.join(PROC, "monthly_kpis.csv"))
    branch = pd.read_csv(os.path.join(PROC, "branch_summary.csv"))
    category = pd.read_csv(os.path.join(PROC, "category_summary.csv"))
    hourly = pd.read_csv(os.path.join(PROC, "hourly_summary.csv"))
    weekday = pd.read_csv(os.path.join(PROC, "weekday_summary.csv"))
    inv_cat = pd.read_csv(os.path.join(PROC, "inventory_by_category.csv"))
    staff = pd.read_csv(os.path.join(PROC, "staff_summary.csv"))

    # 01 monthly revenue & gross profit
    fig, ax = plt.subplots(figsize=(9, 4.2))
    x = monthly.month.str[-2:]
    ax.bar(x, monthly.revenue_usd / 1e3, color=TEAL, alpha=0.85, label="Revenue")
    ax.plot(x, monthly.gross_profit_usd / 1e3, color=NAVY, marker="o", lw=2, label="Gross profit")
    ax.set_title("Monthly revenue and gross profit — 2025 (synthetic data)")
    ax.set_ylabel("$000"); ax.set_xlabel("Month"); ax.legend(frameon=False)
    save(fig, "01_monthly_revenue_profit.png")

    # 02 branch revenue & net margin
    b = branch.sort_values("revenue_usd")
    fig, ax = plt.subplots(figsize=(9, 4.2))
    colors = [RED if m < 0 else TEAL for m in b.net_margin_pct]
    ax.barh(b.branch_name, b.revenue_usd / 1e6, color=colors, alpha=0.88)
    for i, (rev, m) in enumerate(zip(b.revenue_usd / 1e6, b.net_margin_pct)):
        ax.text(rev + 0.02, i, f"${rev:.2f}m  ({m:+.1f}% net)", va="center", fontsize=9)
    ax.set_xlim(0, b.revenue_usd.max() / 1e6 * 1.32)
    ax.set_title("Revenue and net margin by branch — 2025 (synthetic data)")
    ax.set_xlabel("Revenue ($m)")
    save(fig, "02_branch_revenue_margin.png")

    # 03 category revenue share vs margin
    c = category.sort_values("revenue_usd")
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.barh(c.category, c.revenue_usd / 1e6, color=NAVY, alpha=0.85, label="Revenue ($m)")
    ax2 = ax.twiny()
    ax2.scatter(c.gross_margin_pct, c.category, color=AMBER, s=90, zorder=5,
                edgecolor="white", label="Gross margin %")
    for i, m in enumerate(c.gross_margin_pct):
        ax2.text(m + 0.7, i, f"{m:.1f}%", va="center", fontsize=9)
    ax.set_title("Category revenue (bars) vs gross margin (dots) — 2025")
    ax.set_xlabel("Revenue ($m)"); ax2.set_xlabel("Gross margin %")
    ax2.set_xlim(0, 58)
    save(fig, "03_category_revenue_margin.png")

    # 04 peak hours
    fig, ax = plt.subplots(figsize=(9, 4.2))
    cols = [AMBER if h in (19, 20, 21) else TEAL for h in hourly.hour]
    ax.bar(hourly.hour, hourly.revenue_usd / 1e3, color=cols)
    ax.set_title("Revenue by hour of day — evening peak 19:00–21:00 (synthetic data)")
    ax.set_xlabel("Hour"); ax.set_ylabel("Revenue ($000)")
    ax.set_xticks(range(8, 24))
    save(fig, "04_peak_hours.png")

    # 05 weekday pattern
    fig, ax = plt.subplots(figsize=(9, 4.2))
    cols = [RED if d == "Friday" else TEAL for d in weekday.weekday]
    ax.bar(weekday.weekday.str[:3], weekday.transactions / 1e3, color=cols)
    ax.set_title("Transactions by weekday — Friday dip, Saturday peak (synthetic data)")
    ax.set_ylabel("Transactions (000)")
    save(fig, "05_weekday_transactions.png")

    # 06 stockouts & write-offs by category
    ic = inv_cat.sort_values("stockout_days")
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.barh(ic.category, ic.stockout_days, color=RED, alpha=0.75, label="Stockout days (SKU-days)")
    ax2 = ax.twiny()
    ax2.barh(ic.category, ic.writeoff_value_usd / 1e3, color=GREY, alpha=0.45,
             label="Expiry write-offs ($000)")
    ax.set_title("Stockout days and expiry write-offs by category — 2025")
    ax.set_xlabel("Stockout SKU-days"); ax2.set_xlabel("Write-offs ($000)")
    save(fig, "06_stockouts_writeoffs.png")

    # 07 pharmacist performance (top 12 by revenue, margin annotated)
    st = staff.head(12).iloc[::-1]
    fig, ax = plt.subplots(figsize=(9, 5.0))
    ax.barh(st.staff_name, st.revenue_usd / 1e3, color=TEAL, alpha=0.88)
    for i, (rev, m, bk) in enumerate(zip(st.revenue_usd / 1e3, st.gross_margin_pct, st.avg_basket_usd)):
        ax.text(rev + 4, i, f"${rev:,.0f}k · {m:.1f}% margin · ${bk:.0f} basket",
                va="center", fontsize=8.5)
    ax.set_xlim(0, st.revenue_usd.max() / 1e3 * 1.45)
    ax.set_title("Top 12 pharmacists by revenue — 2025 (synthetic data, case-mix differs by branch)")
    ax.set_xlabel("Revenue ($000)")
    save(fig, "07_pharmacist_performance.png")


if __name__ == "__main__":
    main()
