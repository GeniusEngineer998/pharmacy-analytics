# Pharmacy Chain Analytics — 2025 Report

**Author:** Mahmoud

> **Synthetic data disclosure:** every figure in this report comes from synthetic
> data generated with a fixed seed for a **fictional** 6-branch pharmacy chain.
> No real pharmacy, product, customer or employee is represented. The project
> demonstrates a complete, reproducible retail-pharmacy analytics methodology.

## Executive summary

In 2025 the fictional chain served **156,791 transactions**
(379,471 sales lines, 454,876 units) across
6 branches and 122 SKUs in 7 categories.
Revenue (net of discounts and returns) was **$6,507,510** with a
gross profit of **$1,816,833** (27.9% gross
margin). After operating expenses of $1,430,400 and expiry write-offs of
$41,162, net profit was **$345,270**
(5.3% net margin). The average basket was
$41.50 with 2.90 items.

Revenue grew **+10.5% in H2 vs H1** and
+18.3% in Q4 vs Q1, peaking in December. The evening
peak (20:00) alone contributed 10.6% of
annual revenue. **New Cairo** was the most profitable branch
(+7.2% net margin), while **Zamalek**
lost money (-2.9%) — its rent-heavy cost base is not
covered by its lower footfall, despite a healthy gross margin.

## Branch performance

| Branch | Transactions | Revenue | Gross margin | Avg basket | Net profit | Net margin |
|---|---|---|---|---|---|---|
| New Cairo | 33823 | $1,381,984 | 28.4% | $40.86 | $99,161 | +7.2% |
| Nasr City | 29812 | $1,258,765 | 27.3% | $42.22 | $79,357 | +6.3% |
| Maadi | 27303 | $1,091,696 | 28.2% | $39.98 | $58,547 | +5.4% |
| Heliopolis | 24744 | $1,071,066 | 27.5% | $43.29 | $62,424 | +5.8% |
| Giza | 22359 | $952,805 | 27.6% | $42.61 | $67,402 | +7.1% |
| Zamalek | 18750 | $751,194 | 28.5% | $40.06 | $-21,620 | -2.9% |

**Reading the table:** gross margin is fairly even across branches (mix effects are
small); net margin is driven mainly by the fixed-cost base relative to footfall.
Zamalek is the clear problem branch: it would need roughly a
double-digit revenue lift — or a rent renegotiation / smaller footprint — to break even.

## Category economics

| Category | Revenue | Share | Gross margin |
|---|---|---|---|
| Chronic Care | $1,800,299 | 27.7% | 21.6% |
| Prescription | $1,324,350 | 20.4% | 17.4% |
| OTC | $977,262 | 15.0% | 30.3% |
| Vitamins & Supplements | $749,800 | 11.5% | 38.4% |
| Medical Devices | $749,437 | 11.5% | 36.4% |
| Personal Care | $498,431 | 7.7% | 44.0% |
| Baby Care | $407,931 | 6.3% | 29.7% |

**Chronic Care** is the largest revenue category
(27.7% of sales) but earns a thin margin, as expected for
regulated/chronic medication. The profit engine is the front shop:
**Personal Care** earns 44.0% gross margin.
Every point of mix shifted from chronic/prescription toward vitamins, personal care
and devices is worth far more than the same point of revenue growth in medication —
provided service levels on chronic refills (the repeat-visit driver) are protected.

## Products

Top product by revenue: **ParaCeta Capsules** ($329,968).

| Product | Category | Units | Revenue | Gross margin |
|---|---|---|---|---|
| ParaCeta Capsules | OTC | 14761 | $329,968 | 30.6% |
| CardioPlus 500mg Gel | Chronic Care | 12375 | $292,598 | 20.0% |
| GlucoMeter Syrup | Medical Devices | 4789 | $247,779 | 34.5% |
| AmoxiCare Drops | Prescription | 13075 | $223,488 | 12.9% |
| CefaMed Bottle | Prescription | 8882 | $198,701 | 26.1% |
| Pressura 500mg Gel | Chronic Care | 8340 | $142,227 | 20.1% |
| AtorvaStat 100mg Drops | Chronic Care | 5088 | $136,615 | 21.3% |
| BisoproLol 20mg Sachets | Chronic Care | 3917 | $132,573 | 21.7% |
| GlucoBalance 10mg Bottle | Chronic Care | 6781 | $120,833 | 22.7% |
| BabyMilk1 Bottle | Baby Care | 5802 | $115,950 | 29.1% |

## Demand patterns: peaks, seasonality, growth

- **Hour:** demand builds through the morning, dips mid-afternoon and peaks at
  20:00; 19:00–21:00 is the staffing-critical window.
- **Weekday:** Friday is the quietest day and Saturday the busiest, matching the
  Egyptian weekend; rosters should mirror this instead of a flat rota.
- **Month:** February is the trough; cold-and-flu season lifts OTC in Dec–Feb,
  vitamins spike in January and September, and personal care peaks in summer.
  December is the strongest month overall.
- **Growth:** H2 revenue was +10.5% vs H1 and Q4
  +18.3% vs Q1, from a mix of underlying trend and seasonality.

## Customers

64% of baskets were linked to an identified customer
(44,775 unique customers); **57.1%** of them
visited at least twice. Chronic-care refills are the natural retention loop: refill
reminders and adherence follow-up protect both revenue and patient outcomes.
Payment mix: Cash 46%, Card 41%, Mobile Wallet 13%.

## Staff performance

24 pharmacists (of 36 total staff) handled the counters.
Top by revenue: **Sara Zaki** ($388,391).

| Pharmacist | Role | Branch | Transactions | Revenue | Avg basket | Gross margin |
|---|---|---|---|---|---|---|
| Sara Zaki | Pharmacist | BR01 | 9369 | $388,391 | $41.45 | 28.6% |
| Ahmed Aziz | Pharmacist | BR01 | 8766 | $355,831 | $40.59 | 28.3% |
| Nour Samy | Senior Pharmacist | BR01 | 8329 | $339,716 | $40.79 | 28.4% |
| Youssef Ibrahim | Pharmacist | BR06 | 6901 | $326,059 | $47.25 | 27.6% |
| Dalia Saber | Senior Pharmacist | BR02 | 7577 | $324,690 | $42.85 | 27.3% |
| Hana Rashad | Pharmacist | BR02 | 7594 | $324,508 | $42.73 | 27.4% |
| Youssef Ibrahim | Pharmacist | BR02 | 7342 | $309,929 | $42.21 | 27.3% |
| Tarek Mansour | Pharmacist | BR02 | 7299 | $299,637 | $41.05 | 27.3% |
| Omar Wahba | Pharmacist | BR01 | 7359 | $298,047 | $40.50 | 28.4% |
| Hossam Fathy | Pharmacist | BR04 | 6593 | $296,206 | $44.93 | 27.4% |

**Case-mix caveat:** raw revenue rankings favour high-footfall branches and evening
shifts. Compare pharmacists within the same branch and shift pattern, and look at
basket size, discount rate and return rate alongside revenue before drawing
conclusions about individuals.

## Inventory: stockouts, near-expiry and write-offs

Average inventory value was about $559,821 chain-wide.
**9.1% of SKU-branch-months** had at least one stockout day
(1,525 stockout SKU-days in total) — each one is a lost sale and,
for chronic medication, a patient sent to a competitor. Expiry write-offs cost
$41,162 (0.63% of revenue), and
$16,956 of stock was within 90 days of expiry at
December month-end.

| Category | Stockout SKU-days | Expiry write-offs |
|---|---|---|
| OTC | 669 | $3,771 |
| Prescription | 491 | $6,909 |
| Chronic Care | 115 | $12,856 |
| Baby Care | 88 | $2,248 |
| Vitamins & Supplements | 87 | $5,151 |
| Personal Care | 69 | $3,074 |
| Medical Devices | 6 | $7,153 |

Slow-moving front-shop lines drive most near-expiry exposure, while fast chronic
lines drive the stockout risk. The fixes are different: tighter reorder points and
safety stock for chronic A-lines; smaller, more frequent orders and markdown/return-
to-supplier routines for slow movers.

## Suppliers

886 purchase orders were placed with 8 suppliers.
Average lead time was 4.5 days, on-time delivery
84.2% and average fill rate 94.0%.

| Supplier | Orders | Avg lead days | On-time | Fill rate |
|---|---|---|---|---|
| Cairo Health Logistics | 111 | 2.4 | 96.4% | 96.7% |
| Delta Medical Supply | 107 | 3.9 | 96.3% | 94.9% |
| Nile Pharma Distribution | 113 | 3.0 | 94.7% | 97.0% |
| PharmaLink Trading | 110 | 3.7 | 92.7% | 95.9% |
| Sina Medical Group | 109 | 6.0 | 78.9% | 91.3% |
| MedBridge Egypt | 110 | 5.0 | 76.4% | 92.4% |
| Gulf Care Imports | 114 | 7.2 | 72.8% | 90.0% |
| Alexandria Drug Co. | 112 | 4.8 | 66.1% | 93.8% |

The longest-lead importers are also the least reliable; safety stock for SKUs sourced
from them should be set from their actual lead-time variance, not the promised mean.

## Recommendations (prioritised)

1. **Fix Zamalek:** renegotiate rent or shrink the footprint, and grow its
   high-margin front-shop mix (its catchment already skews to personal care/vitamins).
   Target: break-even within two quarters.
2. **Protect the evening peak:** roster senior pharmacists 18:00–22:00 and Saturday;
   trim Friday morning cover. Queue length at peak is the cheapest revenue to win.
3. **Chronic refill programme:** reminders + 90-day refill synchronisation for chronic
   patients; measure repeat rate and stockout-free refill rate monthly.
4. **A-line availability:** raise safety stock/reorder points for the top chronic and
   prescription SKUs; target stockout SKU-months below 5% (from 9.1%).
5. **Expiry discipline:** monthly near-expiry review per branch, markdown ladder at
   90/60/30 days, and smaller order quantities for slow movers; halve write-offs
   (worth ~$20,581 a year at current scale).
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
