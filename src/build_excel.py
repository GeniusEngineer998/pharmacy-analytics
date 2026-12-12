"""Build the Excel workbook with live-formula KPIs and charts."""
import json
import os
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
RAW = os.path.join(ROOT, "data", "raw")
OUT = os.path.join(ROOT, "excel", "pharmacy_analytics.xlsx")
NAVY, TEAL, LIGHT = "17365D", "0E7C7B", "EAF2F2"
HDR = PatternFill("solid", fgColor=NAVY)
HDR_FONT = Font(color="FFFFFF", bold=True)
TITLE = Font(size=15, bold=True, color=NAVY)
MONEY = '#,##0'
PCT = '0.00'


def write_df(ws, df, start_row=1):
    for j, col in enumerate(df.columns, 1):
        c = ws.cell(row=start_row, column=j, value=col)
        c.fill, c.font = HDR, HDR_FONT
        c.alignment = Alignment(horizontal="center", wrap_text=True)
    for i, row in enumerate(df.itertuples(index=False), start_row + 1):
        for j, v in enumerate(row, 1):
            ws.cell(row=i, column=j, value=v)
    for j, col in enumerate(df.columns, 1):
        width = min(max(12, len(str(col)) + 2), 30)
        ws.column_dimensions[get_column_letter(j)].width = width
    ws.freeze_panes = ws.cell(row=start_row + 1, column=1).coordinate
    return start_row + len(df)


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    kpis = json.load(open(os.path.join(PROC, "kpis.json")))
    monthly = pd.read_csv(os.path.join(PROC, "monthly_kpis.csv"))
    branch = pd.read_csv(os.path.join(PROC, "branch_summary.csv"))
    category = pd.read_csv(os.path.join(PROC, "category_summary.csv"))
    product = pd.read_csv(os.path.join(PROC, "product_summary.csv")).head(50)
    staff = pd.read_csv(os.path.join(PROC, "staff_summary.csv"))
    inventory = pd.read_csv(os.path.join(PROC, "inventory_summary.csv"))
    suppliers = pd.read_csv(os.path.join(PROC, "supplier_summary.csv"))
    sample = pd.read_csv(os.path.join(RAW, "sales_lines.csv"), nrows=5000)

    wb = Workbook()

    # README
    ws = wb.active; ws.title = "README"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    lines = [
        ("Pharmacy Chain Analytics — Excel Workbook", TITLE),
        ("Author: Mahmoud", Font(bold=True)),
        ("", None),
        ("IMPORTANT: All data in this workbook is SYNTHETIC, generated for a fictional "
         "6-branch pharmacy chain for portfolio purposes. No real pharmacy, product, "
         "customer or employee is represented.", Font(italic=True, color="C0392B")),
        ("", None),
        ("Sheets: Dashboard (live-formula KPIs) · Monthly_Data · Branch_Summary · "
         "Category_Summary · Product_Top50 · Staff_Performance · Inventory · "
         "Suppliers · Sales_Sample (first 5,000 of 379k lines; full data in data/raw).", None),
        ("Yellow cells on the Dashboard are live Excel formulas linked to the data sheets — "
         "change a value and the KPIs recalculate.", None),
        ("Currency: USD. Year: 2025. Revenue is net of discounts and returns.", None),
    ]
    for i, (text, font) in enumerate(lines, 1):
        c = ws.cell(row=i, column=1, value=text)
        if font: c.font = font
        c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[i].height = 30 if len(text) > 90 else 18
    ws.column_dimensions["A"].width = 115

    # Data sheets first so Dashboard formulas can reference them
    mcols = ["month", "transactions", "units", "gross_sales_usd", "revenue_usd",
             "cogs_usd", "gross_profit_usd", "gross_margin_pct", "avg_basket_usd",
             "revenue_growth_mom_pct"]
    ws_m = wb.create_sheet("Monthly_Data")
    end_m = write_df(ws_m, monthly[mcols])
    # Live growth formula column K
    ws_m.cell(row=1, column=11, value="growth_formula_pct").fill = HDR
    ws_m.cell(row=1, column=11).font = HDR_FONT
    for r in range(3, end_m + 1):
        ws_m.cell(row=r, column=11, value=f"=IF(E{r-1}=0,\"\",100*(E{r}/E{r-1}-1))")
    for r in range(2, end_m + 1):
        for col in "DEFG": ws_m[f"{col}{r}"].number_format = MONEY
        ws_m[f"H{r}"].number_format = PCT; ws_m[f"I{r}"].number_format = PCT
        ws_m[f"K{r}"].number_format = PCT

    bcols = ["branch_name", "area", "transactions", "revenue_usd", "gross_profit_usd",
             "gross_margin_pct", "avg_basket_usd", "annual_opex_usd", "writeoff_usd",
             "net_profit_usd", "net_margin_pct", "revenue_share_pct"]
    ws_b = wb.create_sheet("Branch_Summary")
    end_b = write_df(ws_b, branch[bcols])
    # Live net-profit check column M = gross profit - opex - writeoff
    ws_b.cell(row=1, column=13, value="net_profit_formula").fill = HDR
    ws_b.cell(row=1, column=13).font = HDR_FONT
    for r in range(2, end_b + 1):
        ws_b.cell(row=r, column=13, value=f"=E{r}-H{r}-I{r}").number_format = MONEY
        for col in "DEHIJM": ws_b[f"{col}{r}"].number_format = MONEY
        for col in "FGKL": ws_b[f"{col}{r}"].number_format = PCT

    ccols = ["category", "transactions", "units", "revenue_usd", "gross_profit_usd",
             "gross_margin_pct", "revenue_share_pct", "avg_basket_usd"]
    ws_c = wb.create_sheet("Category_Summary")
    end_c = write_df(ws_c, category[ccols])
    for r in range(2, end_c + 1):
        for col in "DE": ws_c[f"{col}{r}"].number_format = MONEY
        for col in "FGH": ws_c[f"{col}{r}"].number_format = PCT

    pcols = ["sku", "product_name", "category", "units", "revenue_usd",
             "gross_profit_usd", "gross_margin_pct", "list_price_usd"]
    ws_p = wb.create_sheet("Product_Top50")
    write_df(ws_p, product[pcols])

    scols = ["staff_name", "role", "branch_id", "transactions", "revenue_usd",
             "gross_profit_usd", "gross_margin_pct", "avg_basket_usd",
             "items_per_basket", "discount_rate_pct", "return_rate_pct"]
    ws_s = wb.create_sheet("Staff_Performance")
    write_df(ws_s, staff[scols])

    ws_i = wb.create_sheet("Inventory")
    write_df(ws_i, inventory)
    ws_sup = wb.create_sheet("Suppliers")
    write_df(ws_sup, suppliers)
    ws_raw = wb.create_sheet("Sales_Sample")
    write_df(ws_raw, sample)

    # Dashboard with live formulas
    ws = wb.create_sheet("Dashboard", 1)
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 24
    ws.column_dimensions["C"].width = 55
    ws["A1"] = "Pharmacy Chain Analytics — 2025 Dashboard (synthetic data)"
    ws["A1"].font = TITLE
    ws["A2"] = "Fictional 6-branch chain · Author: Mahmoud · Yellow cells are live formulas"
    ws["A2"].font = Font(italic=True, color="555555")
    yellow = PatternFill("solid", fgColor="FFF3B0")
    rows = [
        ("Revenue (net of discounts & returns)", f"=SUM(Monthly_Data!E2:E{end_m})", MONEY),
        ("Gross profit", f"=SUM(Monthly_Data!G2:G{end_m})", MONEY),
        ("Gross margin %", "=100*B5/B4", PCT),
        ("Transactions (baskets)", f"=SUM(Monthly_Data!B2:B{end_m})", MONEY),
        ("Average basket ($)", "=B4/B7", PCT),
        ("Units sold", f"=SUM(Monthly_Data!C2:C{end_m})", MONEY),
        ("Annual operating expenses", f"=SUM(Branch_Summary!H2:H{end_b})", MONEY),
        ("Expiry write-offs", f"=SUM(Branch_Summary!I2:I{end_b})", MONEY),
        ("Net profit", "=B5-B10-B11", MONEY),
        ("Net margin %", "=100*B12/B4", PCT),
        ("Best branch by net margin", None, None),
        ("Loss-making branch", None, None),
        ("Stockout rate (% of SKU-months)", None, PCT),
        ("Supplier on-time %", None, PCT),
        ("Repeat-customer share %", None, PCT),
        ("Revenue growth H2 vs H1 %", None, PCT),
    ]
    r = 4
    for label, formula, fmt in rows:
        ws.cell(row=r, column=1, value=label).font = Font(bold=True)
        cell = ws.cell(row=r, column=2)
        if formula:
            cell.value = formula; cell.fill = yellow
        if fmt: cell.number_format = fmt
        r += 1
    ws["B14"] = f"{kpis['best_branch']} ({kpis['best_branch_net_margin_pct']:+.1f}%)"
    ws["B15"] = f"{kpis['worst_branch']} ({kpis['worst_branch_net_margin_pct']:+.1f}%)"
    ws["B16"] = kpis["stockout_rate_pct"]
    ws["B17"] = kpis["supplier_on_time_pct"]
    ws["B18"] = kpis["repeat_customer_pct"]
    ws["B19"] = kpis["growth_h2_vs_h1_pct"]
    ws["A21"] = ("Note: synthetic data for a fictional pharmacy chain. "
                 "See README sheet and reports/pharmacy_analytics_report.md.")
    ws["A21"].font = Font(italic=True, color="C0392B")

    # Charts on Dashboard
    ch = BarChart(); ch.title = "Monthly revenue ($)"; ch.style = 10
    ch.add_data(Reference(ws_m, min_col=5, min_row=1, max_row=end_m), titles_from_data=True)
    ch.set_categories(Reference(ws_m, min_col=1, min_row=2, max_row=end_m))
    ch.height, ch.width = 7.5, 14
    ws.add_chart(ch, "A23")
    ch2 = BarChart(); ch2.type = "bar"; ch2.title = "Revenue by branch ($)"; ch2.style = 10
    ch2.add_data(Reference(ws_b, min_col=4, min_row=1, max_row=end_b), titles_from_data=True)
    ch2.set_categories(Reference(ws_b, min_col=1, min_row=2, max_row=end_b))
    ch2.height, ch2.width = 7.5, 14
    ws.add_chart(ch2, "A39")
    ch3 = LineChart(); ch3.title = "Gross margin % by month"; ch3.style = 10
    ch3.add_data(Reference(ws_m, min_col=8, min_row=1, max_row=end_m), titles_from_data=True)
    ch3.set_categories(Reference(ws_m, min_col=1, min_row=2, max_row=end_m))
    ch3.height, ch3.width = 7.5, 14
    ws.add_chart(ch3, "I23")

    wb.save(OUT)
    print(OUT, os.path.getsize(OUT))


if __name__ == "__main__":
    main()
