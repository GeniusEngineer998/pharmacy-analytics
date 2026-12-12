# Methodology — Pharmacy Chain Analytics

**Author:** Mahmoud

> All data is **synthetic**, generated for a fictional 6-branch pharmacy chain.
> No real pharmacy, product, customer or employee is represented.

## Data generation (`src/generate_data.py`, fixed seed 20251212)

- **Branches:** 6 fictional Cairo-area branches with different traffic multipliers
  and monthly operating-expense bases (rent-heavy Zamalek, high-footfall New Cairo).
- **Catalogue:** 122 SKUs with invented brand names across 7 categories
  (Prescription, Chronic Care, OTC, Vitamins & Supplements, Personal Care,
  Baby Care, Medical Devices), each with list price, unit cost and a category
  margin profile (thin for medication, rich for front-shop).
- **Demand:** daily baskets per branch ~ Poisson(base × branch multiplier ×
  month seasonality × weekday factor × growth trend). Friday is quiet, Saturday
  busy; December peaks, February troughs. Basket timestamps follow an
  hour-of-day curve peaking at 20:00.
- **Baskets:** size 1–6 lines; category mix tilts by branch (e.g. Zamalek skews to
  personal care/vitamins, Giza to baby care/OTC) and season (OTC in cold-and-flu
  months, vitamins in Jan/Sep, personal care in summer). SKU choice inside a
  category is Zipf-like. Pharmacist skill slightly lifts basket size.
- **Commercials:** category-dependent promotion probability and discount depth,
  loyalty-member extra discount, ~1.8% of lines returned, payment-method mix.
- **Customers:** 64% of baskets carry a customer ID drawn from a skewed
  repeat-visit pool, enabling repeat-customer analysis.
- **Inventory:** monthly branch×SKU snapshots. Closing stock = daily demand ×
  target cover days × lognormal noise; stockout days rise as effective cover
  falls; near-expiry share is higher for slow movers; a fraction of near-expiry
  units becomes expired write-offs valued at cost.
- **Suppliers:** 8 suppliers with different mean/SD lead times and fill-rate
  reliability; purchase orders per branch-supplier-month with promised vs actual
  lead time and on-time flags.

## Analysis (`src/analysis.py`)

Revenue is **net of discounts and returns** (returned lines contribute 0 revenue
and 0 COGS). Gross profit = revenue − COGS. Branch net profit = gross profit −
annual operating expenses − expiry write-offs. The module writes every summary
table in `data/processed/` plus `kpis.json`, which is the single source of
headline figures for the dashboard, Excel workbook, report, README and LinkedIn
post — so all deliverables agree.

## Caveats

- Synthetic data demonstrates methodology; it must never be quoted as real
  market or company performance.
- Staff rankings are confounded by branch footfall and shift mix; compare within
  branch/shift and use basket, discount and return rates alongside revenue.
- Inventory is modelled at monthly snapshot grain, not daily perpetual inventory.
- Operating expenses are a fixed monthly branch cost, not a full cost ledger.
