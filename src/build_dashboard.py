"""Build the offline interactive HTML dashboard (no external dependencies)."""
import json
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROC = os.path.join(ROOT, "data", "processed")
RAW = os.path.join(ROOT, "data", "raw")

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pharmacy Chain Analytics — 2025 Dashboard</title>
<style>
  :root{--teal:#0e7c7b;--navy:#17365d;--amber:#e8a33d;--red:#c0392b;--bg:#f4f7f7;--card:#fff}
  *{box-sizing:border-box} body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:#1c2b33}
  header{background:linear-gradient(120deg,var(--navy),var(--teal));color:#fff;padding:26px 32px}
  header h1{margin:0 0 6px;font-size:26px} header p{margin:0;opacity:.92}
  .badge{display:inline-block;background:var(--amber);color:#3a2a05;font-weight:700;border-radius:20px;padding:2px 12px;font-size:12px;margin-top:10px}
  main{max-width:1180px;margin:0 auto;padding:22px 18px 40px}
  .filters{display:flex;gap:14px;flex-wrap:wrap;background:var(--card);border-radius:14px;padding:16px 18px;box-shadow:0 1px 5px rgba(0,0,0,.07);margin-bottom:18px}
  .filters label{font-size:13px;font-weight:600;color:var(--navy);display:flex;flex-direction:column;gap:5px}
  select{padding:8px 10px;border:1px solid #cfdadd;border-radius:9px;font-size:14px;background:#fff;min-width:170px}
  .kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:14px;margin-bottom:18px}
  .kpi{background:var(--card);border-radius:14px;padding:16px;box-shadow:0 1px 5px rgba(0,0,0,.07);border-top:4px solid var(--teal)}
  .kpi .v{font-size:24px;font-weight:800;color:var(--navy)} .kpi .l{font-size:12.5px;color:#5b6b72;margin-top:3px}
  .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:16px}
  .panel{background:var(--card);border-radius:14px;padding:18px;box-shadow:0 1px 5px rgba(0,0,0,.07)}
  .panel h3{margin:0 0 12px;color:var(--navy);font-size:16px}
  .bar-row{display:grid;grid-template-columns:128px 1fr 92px;align-items:center;gap:9px;margin:6px 0;font-size:13px}
  .track{background:#e7eeee;border-radius:7px;height:17px;overflow:hidden}
  .fill{height:100%;background:var(--teal);border-radius:7px}
  .fill.amber{background:var(--amber)} .fill.navy{background:var(--navy)} .fill.red{background:var(--red)}
  .val{text-align:right;font-variant-numeric:tabular-nums;color:#40525a}
  table{width:100%;border-collapse:collapse;font-size:13px}
  th{text-align:left;color:var(--navy);border-bottom:2px solid #e0e8e8;padding:6px 4px}
  td{padding:6px 4px;border-bottom:1px solid #eef3f3;font-variant-numeric:tabular-nums}
  .neg{color:var(--red);font-weight:700} .pos{color:var(--teal);font-weight:700}
  footer{max-width:1180px;margin:0 auto;padding:0 18px 30px;color:#5b6b72;font-size:13px}
  .note{background:#fff8ea;border:1px solid #f0dcb2;border-radius:12px;padding:13px 16px;margin-bottom:18px;font-size:13.5px}
</style>
</head>
<body>
<header>
  <h1>💊 Pharmacy Chain Analytics — 2025</h1>
  <p>Six-branch fictional pharmacy chain · sales, margin, staff, inventory &amp; suppliers · by Mahmoud</p>
  <span class="badge">SYNTHETIC DATA — fictional chain, for portfolio purposes</span>
</header>
<main>
  <div class="note"><strong>About this data:</strong> every figure here is synthetic,
  generated with a fixed seed for a fictional pharmacy chain. No real pharmacy, product,
  customer or employee is represented. Revenue is net of discounts and returns, in USD.</div>

  <div class="filters">
    <label>Branch <select id="fBranch"><option value="">All branches</option></select></label>
    <label>Month <select id="fMonth"><option value="">All of 2025</option></select></label>
    <label>Category <select id="fCategory"><option value="">All categories</option></select></label>
  </div>

  <section class="kpis" id="kpis"></section>

  <div class="grid">
    <section class="panel"><h3>Revenue by month</h3><div id="chMonthly"></div></section>
    <section class="panel"><h3>Revenue by category</h3><div id="chCategory"></div></section>
    <section class="panel"><h3>Revenue by branch</h3><div id="chBranch"></div></section>
    <section class="panel"><h3>Gross margin % by category</h3><div id="chMargin"></div></section>
    <section class="panel"><h3>Peak hours (chain-wide, full year)</h3><div id="chHourly"></div></section>
    <section class="panel"><h3>Transactions by weekday (chain-wide)</h3><div id="chWeekday"></div></section>
  </div>

  <div class="grid" style="margin-top:16px">
    <section class="panel"><h3>Branch P&amp;L (full year)</h3><div id="tblBranch"></div></section>
    <section class="panel"><h3>Top pharmacists by revenue (full year)</h3><div id="tblStaff"></div></section>
    <section class="panel"><h3>Inventory &amp; expiry (full year)</h3><div id="tblInv"></div></section>
    <section class="panel"><h3>Supplier performance (full year)</h3><div id="tblSup"></div></section>
  </div>
</main>
<footer>Pharmacy Chain Analytics · synthetic data · Python/Pandas · SQL · Excel · Power BI-ready model ·
<a href="https://github.com/GeniusEngineer998/pharmacy-analytics">GitHub repository</a></footer>

<script>
const DATA = __DATA__;
const $ = id => document.getElementById(id);
const fmt$ = v => "$" + Math.round(v).toLocaleString("en-US");
const fmtN = v => Math.round(v).toLocaleString("en-US");

function fillSelect(id, values){
  const sel = $(id);
  values.forEach(v => { const o=document.createElement("option"); o.value=v.value; o.textContent=v.label; sel.appendChild(o); });
}
fillSelect("fBranch", DATA.branches.map(b=>({value:b.branch_id,label:b.branch_name})));
fillSelect("fMonth", DATA.months.map(m=>({value:m,label:m})));
fillSelect("fCategory", DATA.categories.map(c=>({value:c,label:c})));

function bars(el, rows, cls){
  const max = Math.max(...rows.map(r=>r.value), 1);
  el.innerHTML = rows.map(r =>
    `<div class="bar-row"><span>${r.label}</span>
     <div class="track"><div class="fill ${cls||""}" style="width:${(100*r.value/max).toFixed(1)}%"></div></div>
     <span class="val">${r.display}</span></div>`).join("");
}

function render(){
  const fb=$("fBranch").value, fm=$("fMonth").value, fc=$("fCategory").value;
  const rows = DATA.cube.filter(r =>
    (!fb || r.branch_id===fb) && (!fm || r.month===fm) && (!fc || r.category===fc));
  const sum = k => rows.reduce((a,r)=>a+r[k],0);
  const revenue=sum("revenue_usd"), profit=sum("gross_profit_usd"),
        txns=sum("transactions"), units=sum("units"), returns=sum("returns"), lines=sum("lines");
  const kpis = [
    [fmt$(revenue),"Revenue (net)"],
    [fmt$(profit),"Gross profit"],
    [(revenue?100*profit/revenue:0).toFixed(1)+"%","Gross margin"],
    [fmtN(txns),"Transactions"],
    [fmt$(txns?revenue/txns:0),"Average basket"],
    [fmtN(units),"Units sold"],
    [(txns?units/txns:0).toFixed(2),"Items per basket"],
    [(lines?100*returns/lines:0).toFixed(1)+"%","Return rate (lines)"],
  ];
  $("kpis").innerHTML = kpis.map(k=>`<div class="kpi"><div class="v">${k[0]}</div><div class="l">${k[1]}</div></div>`).join("");

  const group = (key, labelFn) => {
    const m = {};
    rows.forEach(r=>{ const k=r[key]; m[k]=m[k]||{rev:0,prof:0}; m[k].rev+=r.revenue_usd; m[k].prof+=r.gross_profit_usd; });
    return Object.entries(m).map(([k,v])=>({key:k,label:labelFn(k),...v}));
  };
  bars($("chMonthly"), group("month",k=>k).sort((a,b)=>a.key<b.key?-1:1)
        .map(r=>({label:r.label,value:r.rev,display:fmt$(r.rev)})));
  bars($("chCategory"), group("category",k=>k).sort((a,b)=>b.rev-a.rev)
        .map(r=>({label:r.label,value:r.rev,display:fmt$(r.rev)})), "navy");
  const bname = Object.fromEntries(DATA.branches.map(b=>[b.branch_id,b.branch_name]));
  bars($("chBranch"), group("branch_id",k=>bname[k]).sort((a,b)=>b.rev-a.rev)
        .map(r=>({label:r.label,value:r.rev,display:fmt$(r.rev)})));
  bars($("chMargin"), group("category",k=>k)
        .map(r=>({label:r.label,value:r.rev?100*r.prof/r.rev:0}))
        .sort((a,b)=>b.value-a.value)
        .map(r=>({label:r.label,value:r.value,display:r.value.toFixed(1)+"%"})), "amber");
}
["fBranch","fMonth","fCategory"].forEach(id=>$(id).addEventListener("change",render));

bars($("chHourly"), DATA.hourly.map(r=>({label:r.hour+":00",value:r.revenue_usd,display:fmt$(r.revenue_usd)})),
     "amber");
bars($("chWeekday"), DATA.weekday.map(r=>({label:r.weekday.slice(0,3),value:r.transactions,
     display:fmtN(r.transactions)})), "navy");

$("tblBranch").innerHTML = "<table><tr><th>Branch</th><th>Revenue</th><th>Gross %</th><th>Net profit</th><th>Net %</th></tr>" +
  DATA.branchSummary.map(b=>`<tr><td>${b.branch_name}</td><td>${fmt$(b.revenue_usd)}</td>
    <td>${b.gross_margin_pct.toFixed(1)}%</td>
    <td class="${b.net_profit_usd<0?"neg":"pos"}">${fmt$(b.net_profit_usd)}</td>
    <td class="${b.net_margin_pct<0?"neg":"pos"}">${b.net_margin_pct.toFixed(1)}%</td></tr>`).join("") + "</table>";

$("tblStaff").innerHTML = "<table><tr><th>Pharmacist</th><th>Branch</th><th>Revenue</th><th>Basket</th><th>Margin %</th></tr>" +
  DATA.staffTop.map(s=>`<tr><td>${s.staff_name}</td><td>${s.branch_name}</td>
    <td>${fmt$(s.revenue_usd)}</td><td>${fmt$(s.avg_basket_usd)}</td>
    <td>${s.gross_margin_pct.toFixed(1)}%</td></tr>`).join("") + "</table>" +
  "<p style='font-size:12px;color:#5b6b72'>Case-mix differs by branch — compare within a branch first.</p>";

$("tblInv").innerHTML = "<table><tr><th>Branch</th><th>Stockout rate</th><th>Stockout days</th><th>Write-offs</th><th>Near-expiry (Dec)</th></tr>" +
  DATA.inventory.map(i=>`<tr><td>${i.branch_name}</td><td>${i.stockout_rate_pct.toFixed(1)}%</td>
    <td>${fmtN(i.stockout_days_total)}</td><td>${fmt$(i.writeoff_value_usd)}</td>
    <td>${fmt$(i.near_expiry_value_dec_usd)}</td></tr>`).join("") + "</table>";

$("tblSup").innerHTML = "<table><tr><th>Supplier</th><th>Orders</th><th>Lead days</th><th>On-time %</th><th>Fill %</th></tr>" +
  DATA.suppliers.map(s=>`<tr><td>${s.supplier_name}</td><td>${s.orders}</td>
    <td>${s.avg_lead_days.toFixed(1)}</td><td>${s.on_time_pct.toFixed(1)}%</td>
    <td>${s.avg_fill_rate_pct.toFixed(1)}%</td></tr>`).join("") + "</table>";

render();
</script>
</body>
</html>
"""


def main():
    cube = pd.read_csv(os.path.join(PROC, "dashboard_cube.csv"))
    branches = pd.read_csv(os.path.join(RAW, "branches.csv"))
    branch_summary = pd.read_csv(os.path.join(PROC, "branch_summary.csv"))
    staff = pd.read_csv(os.path.join(PROC, "staff_summary.csv")).head(10)
    staff = staff.merge(branches[["branch_id", "branch_name"]], on="branch_id")
    inventory = pd.read_csv(os.path.join(PROC, "inventory_summary.csv")).merge(
        branches[["branch_id", "branch_name"]], on="branch_id")
    data = {
        "cube": cube[["month", "branch_id", "category", "transactions", "lines",
                      "units", "revenue_usd", "gross_profit_usd", "returns"]]
                .round(2).to_dict("records"),
        "branches": branches[["branch_id", "branch_name"]].to_dict("records"),
        "months": sorted(cube.month.unique().tolist()),
        "categories": sorted(cube.category.unique().tolist()),
        "hourly": pd.read_csv(os.path.join(PROC, "hourly_summary.csv"))
                    [["hour", "revenue_usd"]].round(2).to_dict("records"),
        "weekday": pd.read_csv(os.path.join(PROC, "weekday_summary.csv"))
                     [["weekday", "transactions"]].to_dict("records"),
        "branchSummary": branch_summary[["branch_name", "revenue_usd", "gross_margin_pct",
                                         "net_profit_usd", "net_margin_pct"]]
                         .round(2).to_dict("records"),
        "staffTop": staff[["staff_name", "branch_name", "revenue_usd",
                           "avg_basket_usd", "gross_margin_pct"]].round(2).to_dict("records"),
        "inventory": inventory[["branch_name", "stockout_rate_pct", "stockout_days_total",
                                "writeoff_value_usd", "near_expiry_value_dec_usd"]]
                     .round(2).to_dict("records"),
        "suppliers": pd.read_csv(os.path.join(PROC, "supplier_summary.csv"))
                       [["supplier_name", "orders", "avg_lead_days", "on_time_pct",
                         "avg_fill_rate_pct"]].round(2).to_dict("records"),
    }
    html = HTML.replace("__DATA__", json.dumps(data))
    out = os.path.join(ROOT, "dashboard", "index.html")
    open(out, "w").write(html)
    redirect = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>Pharmacy Chain Analytics</title>
<meta http-equiv="refresh" content="0; url=dashboard/">
</head><body><p>Redirecting to the <a href="dashboard/">dashboard</a>…</p></body></html>
"""
    open(os.path.join(ROOT, "index.html"), "w").write(redirect)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
