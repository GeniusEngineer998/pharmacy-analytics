"""Generate the English report (Markdown + PDF), README and LinkedIn post.

All figures are read from data/processed/kpis.json and the summary tables so
every deliverable shows identical headline numbers. All data is synthetic.
"""
import json
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
REPO = "https://github.com/GeniusEngineer998/pharmacy-analytics"
DASH = "https://geniusengineer998.github.io/pharmacy-analytics/"


def money(v):
    return f"${v:,.0f}"


def md_table(df, cols, headers=None):
    headers = headers or cols
    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join("---" for _ in cols) + "|"]
    for row in df.itertuples(index=False):
        d = dict(zip(df.columns, row))
        out.append("| " + " | ".join(str(d[c]) for c in cols) + " |")
    return "\n".join(out)


def build_texts(k, branch, category, monthly, staff, product, inv_cat, suppliers):
    b = branch.copy()
    b["revenue"] = b.revenue_usd.map(money); b["net"] = b.net_profit_usd.map(money)
    b["gm"] = b.gross_margin_pct.map(lambda x: f"{x:.1f}%")
    b["nm"] = b.net_margin_pct.map(lambda x: f"{x:+.1f}%")
    b["basket"] = b.avg_basket_usd.map(lambda x: f"${x:,.2f}")
    c = category.copy()
    c["revenue"] = c.revenue_usd.map(money)
    c["share"] = c.revenue_share_pct.map(lambda x: f"{x:.1f}%")
    c["gm"] = c.gross_margin_pct.map(lambda x: f"{x:.1f}%")
    st = staff.head(10).copy()
    st["revenue"] = st.revenue_usd.map(money)
    st["basket"] = st.avg_basket_usd.map(lambda x: f"${x:,.2f}")
    st["gm"] = st.gross_margin_pct.map(lambda x: f"{x:.1f}%")
    pr = product.head(10).copy()
    pr["revenue"] = pr.revenue_usd.map(money)
    pr["gm"] = pr.gross_margin_pct.map(lambda x: f"{x:.1f}%")
    ic = inv_cat.sort_values("stockout_days", ascending=False).copy()
    ic["wo"] = ic.writeoff_value_usd.map(money)
    sup = suppliers.sort_values("on_time_pct", ascending=False).copy()
    sup["ot"] = sup.on_time_pct.map(lambda x: f"{x:.1f}%")
    sup["fill"] = sup.avg_fill_rate_pct.map(lambda x: f"{x:.1f}%")
    sup["lead"] = sup.avg_lead_days.map(lambda x: f"{x:.1f}")

    report = f"""# Pharmacy Chain Analytics — 2025 Report

**Author:** Mahmoud

> **Synthetic data disclosure:** every figure in this report comes from synthetic
> data generated with a fixed seed for a **fictional** 6-branch pharmacy chain.
> No real pharmacy, product, customer or employee is represented. The project
> demonstrates a complete, reproducible retail-pharmacy analytics methodology.

## Executive summary

In 2025 the fictional chain served **{k['transactions']:,} transactions**
({k['sales_lines']:,} sales lines, {k['units_sold']:,} units) across
{k['branches']} branches and {k['skus']} SKUs in {k['categories']} categories.
Revenue (net of discounts and returns) was **{money(k['revenue_usd'])}** with a
gross profit of **{money(k['gross_profit_usd'])}** ({k['gross_margin_pct']:.1f}% gross
margin). After operating expenses of {money(k['opex_usd'])} and expiry write-offs of
{money(k['writeoff_usd'])}, net profit was **{money(k['net_profit_usd'])}**
({k['net_margin_pct']:.1f}% net margin). The average basket was
${k['avg_basket_usd']:.2f} with {k['items_per_basket']:.2f} items.

Revenue grew **{k['growth_h2_vs_h1_pct']:+.1f}% in H2 vs H1** and
{k['growth_q4_vs_q1_pct']:+.1f}% in Q4 vs Q1, peaking in December. The evening
peak ({k['peak_hour']}:00) alone contributed {k['peak_hour_revenue_share_pct']:.1f}% of
annual revenue. **{k['best_branch']}** was the most profitable branch
({k['best_branch_net_margin_pct']:+.1f}% net margin), while **{k['worst_branch']}**
lost money ({k['worst_branch_net_margin_pct']:+.1f}%) — its rent-heavy cost base is not
covered by its lower footfall, despite a healthy gross margin.

## Branch performance

{md_table(b, ["branch_name","transactions","revenue","gm","basket","net","nm"],
          ["Branch","Transactions","Revenue","Gross margin","Avg basket","Net profit","Net margin"])}

**Reading the table:** gross margin is fairly even across branches (mix effects are
small); net margin is driven mainly by the fixed-cost base relative to footfall.
{k['worst_branch']} is the clear problem branch: it would need roughly a
double-digit revenue lift — or a rent renegotiation / smaller footprint — to break even.

## Category economics

{md_table(c, ["category","revenue","share","gm"],
          ["Category","Revenue","Share","Gross margin"])}

**{k['top_category']}** is the largest revenue category
({k['top_category_share_pct']:.1f}% of sales) but earns a thin margin, as expected for
regulated/chronic medication. The profit engine is the front shop:
**{k['best_margin_category']}** earns {k['best_margin_category_pct']:.1f}% gross margin.
Every point of mix shifted from chronic/prescription toward vitamins, personal care
and devices is worth far more than the same point of revenue growth in medication —
provided service levels on chronic refills (the repeat-visit driver) are protected.

## Products

Top product by revenue: **{k['top_product']}** ({money(k['top_product_revenue_usd'])}).

{md_table(pr, ["product_name","category","units","revenue","gm"],
          ["Product","Category","Units","Revenue","Gross margin"])}

## Demand patterns: peaks, seasonality, growth

- **Hour:** demand builds through the morning, dips mid-afternoon and peaks at
  {k['peak_hour']}:00; 19:00–21:00 is the staffing-critical window.
- **Weekday:** Friday is the quietest day and Saturday the busiest, matching the
  Egyptian weekend; rosters should mirror this instead of a flat rota.
- **Month:** February is the trough; cold-and-flu season lifts OTC in Dec–Feb,
  vitamins spike in January and September, and personal care peaks in summer.
  December is the strongest month overall.
- **Growth:** H2 revenue was {k['growth_h2_vs_h1_pct']:+.1f}% vs H1 and Q4
  {k['growth_q4_vs_q1_pct']:+.1f}% vs Q1, from a mix of underlying trend and seasonality.

## Customers

{k['identified_basket_share_pct']:.0f}% of baskets were linked to an identified customer
({k['unique_customers']:,} unique customers); **{k['repeat_customer_pct']:.1f}%** of them
visited at least twice. Chronic-care refills are the natural retention loop: refill
reminders and adherence follow-up protect both revenue and patient outcomes.
Payment mix: {", ".join(f"{m} {v:.0f}%" for m, v in k['payment_mix'].items())}.

## Staff performance

{k['pharmacists']} pharmacists (of {k['staff_total']} total staff) handled the counters.
Top by revenue: **{k['top_pharmacist']}** ({money(k['top_pharmacist_revenue_usd'])}).

{md_table(st, ["staff_name","role","branch_id","transactions","revenue","basket","gm"],
          ["Pharmacist","Role","Branch","Transactions","Revenue","Avg basket","Gross margin"])}

**Case-mix caveat:** raw revenue rankings favour high-footfall branches and evening
shifts. Compare pharmacists within the same branch and shift pattern, and look at
basket size, discount rate and return rate alongside revenue before drawing
conclusions about individuals.

## Inventory: stockouts, near-expiry and write-offs

Average inventory value was about {money(k['avg_stock_value_usd'])} chain-wide.
**{k['stockout_rate_pct']:.1f}% of SKU-branch-months** had at least one stockout day
({k['stockout_days_total']:,} stockout SKU-days in total) — each one is a lost sale and,
for chronic medication, a patient sent to a competitor. Expiry write-offs cost
{money(k['writeoff_usd'])} ({k['writeoff_pct_revenue']:.2f}% of revenue), and
{money(k['near_expiry_value_dec_usd'])} of stock was within 90 days of expiry at
December month-end.

{md_table(ic, ["category","stockout_days","wo"],
          ["Category","Stockout SKU-days","Expiry write-offs"])}

Slow-moving front-shop lines drive most near-expiry exposure, while fast chronic
lines drive the stockout risk. The fixes are different: tighter reorder points and
safety stock for chronic A-lines; smaller, more frequent orders and markdown/return-
to-supplier routines for slow movers.

## Suppliers

{k['purchase_orders']:,} purchase orders were placed with {k['suppliers']} suppliers.
Average lead time was {k['supplier_avg_lead_days']:.1f} days, on-time delivery
{k['supplier_on_time_pct']:.1f}% and average fill rate {k['supplier_fill_rate_pct']:.1f}%.

{md_table(sup, ["supplier_name","orders","lead","ot","fill"],
          ["Supplier","Orders","Avg lead days","On-time","Fill rate"])}

The longest-lead importers are also the least reliable; safety stock for SKUs sourced
from them should be set from their actual lead-time variance, not the promised mean.

## Recommendations (prioritised)

1. **Fix {k['worst_branch']}:** renegotiate rent or shrink the footprint, and grow its
   high-margin front-shop mix (its catchment already skews to personal care/vitamins).
   Target: break-even within two quarters.
2. **Protect the evening peak:** roster senior pharmacists 18:00–22:00 and Saturday;
   trim Friday morning cover. Queue length at peak is the cheapest revenue to win.
3. **Chronic refill programme:** reminders + 90-day refill synchronisation for chronic
   patients; measure repeat rate and stockout-free refill rate monthly.
4. **A-line availability:** raise safety stock/reorder points for the top chronic and
   prescription SKUs; target stockout SKU-months below 5% (from {k['stockout_rate_pct']:.1f}%).
5. **Expiry discipline:** monthly near-expiry review per branch, markdown ladder at
   90/60/30 days, and smaller order quantities for slow movers; halve write-offs
   (worth ~{money(k['writeoff_usd']/2)} a year at current scale).
6. **Mix shift, carefully:** attach vitamins/personal-care to chronic baskets with
   pharmacist-led recommendations — margin-accretive without discounting medication.
7. **Supplier scorecards:** quarterly lead-time/fill-rate reviews; dual-source the
   SKUs that depend on the slowest importer.

## Methodology & reproducibility

Synthetic data was generated in Python (NumPy/Pandas) with a fixed seed
(`src/generate_data.py`): branch traffic multipliers, weekday/month seasonality,
hour-of-day demand curve, category mix tilts per branch and season, Zipf-like SKU
demand, promotions, returns, repeat customers, monthly inventory snapshots with
stockouts and expiry, and supplier purchase orders with lead-time variation.
`src/analysis.py` builds every summary table and `kpis.json`; the dashboard, Excel
workbook, charts, this report and the LinkedIn post all read those outputs, so the
figures agree everywhere. Run `python run_all.py` to rebuild everything end to end.
See `docs/methodology.md` and `docs/data_dictionary.md` for details.
"""

    readme = f"""# Pharmacy Chain Analytics

**Author:** Mahmoud

> **Synthetic data:** this project uses realistic synthetic data generated for a
> **fictional** 6-branch pharmacy chain. No real pharmacy, product, customer or
> employee is represented.

A complete data-analysis project on one year (2025) of pharmacy-chain operations:
sales and profitability by branch, category and product; peak hours/days/months and
growth; pharmacist performance; inventory stockouts, near-expiry stock and expiry
write-offs; and supplier lead-time reliability.

## Headline results (2025, synthetic)

- **{k['transactions']:,} transactions**, {k['units_sold']:,} units, {k['skus']} SKUs,
  {k['branches']} branches, {k['pharmacists']} pharmacists
- Revenue **{money(k['revenue_usd'])}**, gross margin **{k['gross_margin_pct']:.1f}%**,
  net profit **{money(k['net_profit_usd'])}** ({k['net_margin_pct']:.1f}% net margin)
- Average basket **${k['avg_basket_usd']:.2f}** · repeat customers **{k['repeat_customer_pct']:.1f}%**
- Growth **{k['growth_h2_vs_h1_pct']:+.1f}% H2 vs H1** · peak hour **{k['peak_hour']}:00** ·
  peak month **December**
- Best branch **{k['best_branch']}** ({k['best_branch_net_margin_pct']:+.1f}% net);
  loss-making **{k['worst_branch']}** ({k['worst_branch_net_margin_pct']:+.1f}% net)
- Stockouts in **{k['stockout_rate_pct']:.1f}%** of SKU-branch-months; expiry write-offs
  **{money(k['writeoff_usd'])}** ({k['writeoff_pct_revenue']:.2f}% of revenue)
- Supplier on-time **{k['supplier_on_time_pct']:.1f}%**, average lead time
  **{k['supplier_avg_lead_days']:.1f} days**, fill rate **{k['supplier_fill_rate_pct']:.1f}%**

## Live dashboard

{DASH}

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
`src/generate_data.py`.

## Tools

Python · Pandas · NumPy · Matplotlib · openpyxl · SQL (SQLite) · Excel · Power BI (model package)
"""

    linkedin = f"""# LinkedIn post — Pharmacy Chain Analytics

Suggested images (in order): `reports/figures/01_monthly_revenue_profit.png`,
`02_branch_revenue_margin.png`, `03_category_revenue_margin.png`,
`04_peak_hours.png`. The synthetic-data disclosure line stays in the text.

---

## النسخة العربية

💊 خلصت مشروع تحليل بيانات كامل لسلسلة صيدليات — من بناء البيانات لحد SQL وExcel وPower BI ولوحة تحليل تفاعلية.

حللت سنة كاملة (2025) من عمليات سلسلة صيدليات افتراضية من 6 فروع: {k['transactions']:,} عملية بيع، {k['units_sold']:,} وحدة، {k['skus']} منتج في {k['categories']} فئات، و{k['pharmacists']} صيدلي.

📊 أهم النتائج:
• إيرادات {k['revenue_usd']/1e6:.2f} مليون دولار، هامش ربح إجمالي {k['gross_margin_pct']:.1f}% وصافي ربح {money(k['net_profit_usd'])} ({k['net_margin_pct']:.1f}%)
• متوسط سلة الشراء ${k['avg_basket_usd']:.0f} ونسبة العملاء المتكررين {k['repeat_customer_pct']:.0f}%
• نمو الإيرادات {k['growth_h2_vs_h1_pct']:+.1f}% في النصف التاني من السنة، والذروة الساعة {k['peak_hour']}:00 وفي شهر ديسمبر، ويوم الجمعة هو الأهدى
• أقوى فرع: {k['best_branch']} بهامش صافي {k['best_branch_net_margin_pct']:+.1f}% — وفرع {k['worst_branch']} بيخسر ({k['worst_branch_net_margin_pct']:+.1f}%) بسبب الإيجار العالي مقابل حركة أقل
• أكبر فئة إيرادات: أدوية الأمراض المزمنة، لكن أعلى هامش ربح في العناية الشخصية ({k['best_margin_category_pct']:.0f}%)
• نفاد المخزون حصل في {k['stockout_rate_pct']:.1f}% من حالات المنتج-الفرع-الشهر، وخسائر انتهاء الصلاحية {money(k['writeoff_usd'])}
• التزام الموردين بالتسليم في الميعاد {k['supplier_on_time_pct']:.0f}% ومتوسط زمن التوريد {k['supplier_avg_lead_days']:.1f} يوم

🛠️ المشروع يشمل:
• بيانات على مستوى كل سطر بيع بموسمية وساعات ذروة وسلوك عملاء واقعي
• تحليل ربحية لكل فرع وفئة ومنتج، وأداء الصيادلة، والمخزون والنواقص وقرب انتهاء الصلاحية
• قاعدة بيانات SQL بـ12 استعلام تحليلي، وملف Excel بمؤشرات ومعادلات حية
• نموذج Power BI بنظام Star Schema ومقاييس DAX
• لوحة تحليل تفاعلية بفلاتر الفرع والشهر والفئة، وتقرير مفصل بالإنجليزية بتوصيات عملية

المشروع مبني ببيانات تجريبية لسلسلة صيدليات افتراضية، وهدفه عرض منهجية تحليل بيانات الصيدليات كاملة بشكل قابل لإعادة الإنتاج.

🔗 اللوحة التفاعلية: {DASH}
🔗 المشروع كامل على GitHub: {REPO}

#DataAnalysis #Python #Pandas #SQL #Excel #PowerBI #HealthcareAnalytics #تحليل_بيانات

---

## English version

💊 I built a complete pharmacy chain data analysis project — from data generation to SQL, Excel, Power BI and an interactive dashboard.

I analysed one full year (2025) of a fictional 6-branch pharmacy chain: {k['transactions']:,} transactions, {k['units_sold']:,} units, {k['skus']} SKUs across {k['categories']} categories, and {k['pharmacists']} pharmacists.

📊 Key findings:
• {money(k['revenue_usd'])} revenue, {k['gross_margin_pct']:.1f}% gross margin and {money(k['net_profit_usd'])} net profit ({k['net_margin_pct']:.1f}%)
• ${k['avg_basket_usd']:.0f} average basket and {k['repeat_customer_pct']:.0f}% repeat customers
• Revenue grew {k['growth_h2_vs_h1_pct']:+.1f}% in H2 vs H1; peak hour {k['peak_hour']}:00, peak month December, Friday is the quietest day
• Best branch: {k['best_branch']} ({k['best_branch_net_margin_pct']:+.1f}% net margin) — while {k['worst_branch']} loses money ({k['worst_branch_net_margin_pct']:+.1f}%) because high rent meets lower footfall
• Chronic Care is the biggest revenue category, but Personal Care earns the best margin ({k['best_margin_category_pct']:.0f}%)
• Stockouts hit {k['stockout_rate_pct']:.1f}% of SKU-branch-months; expiry write-offs cost {money(k['writeoff_usd'])}
• Suppliers delivered on time {k['supplier_on_time_pct']:.0f}% of the time, with a {k['supplier_avg_lead_days']:.1f}-day average lead time

🛠️ The project includes:
• Line-level sales data with realistic seasonality, peak hours and customer behaviour
• Profitability by branch, category and product; pharmacist performance; inventory, stockouts and near-expiry analysis
• SQL database with 12 analytical queries and an Excel workbook with live-formula KPIs
• Power BI star-schema model with DAX measures
• Interactive dashboard with branch/month/category filters and a detailed English report with prioritised recommendations

The project uses synthetic data for a fictional pharmacy chain and demonstrates a complete, reproducible pharmacy data analysis methodology.

🔗 Live dashboard: {DASH}
🔗 Full project on GitHub: {REPO}

#DataAnalysis #Python #Pandas #SQL #Excel #PowerBI #HealthcareAnalytics #DataVisualization
"""
    return report, readme, linkedin


def build_pdf(report_md, path):
    """Render a clean PDF from the report's key sections (reportlab if present)."""
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import mm
        from reportlab.lib import colors
        from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                        Table, TableStyle, Image, PageBreak)
    except ImportError:
        print("reportlab not installed — skipping PDF (Markdown report still written)")
        return False
    styles = getSampleStyleSheet()
    h1 = ParagraphStyle("h1", parent=styles["Title"], textColor=colors.HexColor("#17365d"))
    h2 = ParagraphStyle("h2", parent=styles["Heading2"], textColor=colors.HexColor("#0e7c7b"))
    body = ParagraphStyle("body", parent=styles["BodyText"], leading=15, spaceAfter=7)
    small = ParagraphStyle("small", parent=body, fontSize=8.5, leading=11)
    story = []
    lines = report_md.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if line.startswith("|") and i + 1 < len(lines) and set(lines[i + 1]) <= set("|- "):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip("|").split("|")]
                if not set(lines[i]) <= set("|- "):
                    rows.append([Paragraph(c, small) for c in cells])
                i += 1
            t = Table(rows, repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365d")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#cfdadd")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eaf2f2")]),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ]))
            story += [t, Spacer(1, 5 * mm)]
            continue
        if line.startswith("# "):
            story.append(Paragraph(line[2:], h1))
        elif line.startswith("## "):
            story.append(Paragraph(line[3:], h2))
        elif line.startswith("- "):
            story.append(Paragraph("• " + line[2:].replace("**", ""), body))
        elif line.strip() and not line.startswith(">"):
            story.append(Paragraph(line.replace("**", "").replace("`", ""), body))
        elif line.startswith(">"):
            story.append(Paragraph(line.lstrip("> ").replace("**", ""), small))
        i += 1
    fig_dir = os.path.join(ROOT, "reports", "figures")
    figs = sorted(f for f in os.listdir(fig_dir) if f.endswith(".png")) \
        if os.path.isdir(fig_dir) else []
    if figs:
        story += [PageBreak(), Paragraph("Appendix — Figures", h2)]
        for f in figs:
            story.append(Image(os.path.join(fig_dir, f), width=170 * mm, height=80 * mm))
            story.append(Spacer(1, 6 * mm))
    SimpleDocTemplate(path, pagesize=A4, topMargin=16 * mm, bottomMargin=16 * mm,
                      leftMargin=16 * mm, rightMargin=16 * mm,
                      title="Pharmacy Chain Analytics — 2025 Report",
                      author="Mahmoud").build(story)
    print(path, os.path.getsize(path))
    return True


def main():
    k = json.load(open(os.path.join(PROC, "kpis.json")))
    branch = pd.read_csv(os.path.join(PROC, "branch_summary.csv"))
    category = pd.read_csv(os.path.join(PROC, "category_summary.csv"))
    monthly = pd.read_csv(os.path.join(PROC, "monthly_kpis.csv"))
    staff = pd.read_csv(os.path.join(PROC, "staff_summary.csv"))
    product = pd.read_csv(os.path.join(PROC, "product_summary.csv"))
    inv_cat = pd.read_csv(os.path.join(PROC, "inventory_by_category.csv"))
    suppliers = pd.read_csv(os.path.join(PROC, "supplier_summary.csv"))
    report, readme, linkedin = build_texts(k, branch, category, monthly, staff,
                                           product, inv_cat, suppliers)
    os.makedirs(os.path.join(ROOT, "reports"), exist_ok=True)
    open(os.path.join(ROOT, "reports", "pharmacy_analytics_report.md"), "w").write(report)
    open(os.path.join(ROOT, "reports", "linkedin_post.md"), "w").write(linkedin)
    open(os.path.join(ROOT, "README.md"), "w").write(readme)
    build_pdf(report, os.path.join(ROOT, "reports", "pharmacy_analytics_report.pdf"))
    print("report, README, LinkedIn post written")


if __name__ == "__main__":
    main()
