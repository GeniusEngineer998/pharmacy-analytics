"""Generate realistic synthetic data for a fictional 6-branch pharmacy chain (2025).

All data is synthetic, generated with a fixed seed for full reproducibility.
No real pharmacy, product, customer or employee is represented.
"""
import os
import numpy as np
import pandas as pd

SEED = 20251212
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
rng = np.random.default_rng(SEED)

BRANCHES = [
    # branch_id, name, area, traffic multiplier, monthly opex (USD), opened
    ("BR01", "New Cairo", "New Cairo", 1.35, 23800, "2019-03-01"),
    ("BR02", "Nasr City", "Nasr City", 1.20, 21400, "2017-06-15"),
    ("BR03", "Maadi", "Maadi", 1.10, 20200, "2018-01-20"),
    ("BR04", "Heliopolis", "Heliopolis", 1.00, 18800, "2016-09-01"),
    ("BR05", "Zamalek", "Zamalek", 0.75, 19200, "2020-02-10"),
    ("BR06", "Giza", "Giza", 0.90, 15800, "2019-11-05"),
]

# category: (line share, mean price USD, target gross margin, SKUs, cover days)
CATEGORIES = {
    "Prescription":        (0.22, 14.0, 0.18, 22, 30),
    "Chronic Care":        (0.18, 22.0, 0.20, 18, 40),
    "OTC":                 (0.24,  6.0, 0.32, 24, 28),
    "Vitamins & Supplements": (0.12, 12.0, 0.42, 18, 45),
    "Personal Care":       (0.12,  9.0, 0.45, 18, 42),
    "Baby Care":           (0.07, 11.0, 0.30, 12, 35),
    "Medical Devices":     (0.05, 28.0, 0.38, 10, 55),
}

# Fictional brand stems per category (invented names, no real brands)
BRAND_STEMS = {
    "Prescription": ["AmoxiCare", "CefaMed", "AzithroPlus", "OmepraZol", "PantoCare",
                     "CiproVax", "MetroZole", "ClariMed", "DoxyCare", "LevoFlox",
                     "HydroZine", "PredniSol", "DicloFen", "TramaDol", "GabaPentin",
                     "SerraTine", "FluoxeCare", "AlpraZol", "DiazepamX", "CodeiPlus",
                     "MorphiCare", "InsulaPen"],
    "Chronic Care": ["CardioPlus", "Pressura", "GlucoBalance", "MetforMin", "AtorvaStat",
                     "LosarTan", "AmloDipine", "BisoproLol", "WarfaCare", "ClopiDogrel",
                     "ThyroXine", "InsuLenta", "SitagliptinX", "EmpagliCare", "ValsarTan",
                     "HydroChloro", "AllopuRinol", "ColchiCare"],
    "OTC": ["ParaCeta", "IbuProfenX", "ColdAway", "CoughLess", "AntiHist", "ThroatCalm",
            "NasalClear", "EyeRelief", "EarDropsX", "AntacidPlus", "DigestEase",
            "PainAway", "FeverDown", "AllerFree", "SinusCare", "LozengesX",
            "BandAidPro", "AntisepticX", "BurnGel", "MuscleRub", "HeadacheX",
            "StomachCalm", "DiarrheaStop", "ConstiRelief"],
    "Vitamins & Supplements": ["VitaD3", "OmegaPure", "MultiVita", "IronPlus", "CalciMag",
                               "ZincBoost", "VitC1000", "BComplex", "MagneSium", "ProBioTic",
                               "CollaGen", "HairVit", "EnergyBoost", "ImmuneShield",
                               "JointCare", "EyeVit", "PrenatalVit", "KidsVit"],
    "Personal Care": ["SkinGlow", "HydraCream", "SunShield", "HairSilk", "ShampooPro",
                      "BodyLotion", "FaceWashX", "AntiAge", "LipCare", "HandCream",
                      "DeoFresh", "ToothCare", "MouthWashX", "SoapPure", "ShaveGel",
                      "NailCare", "PerfumeMist", "AcneClear"],
    "Baby Care": ["BabyMilk1", "BabyMilk2", "DiaperSoft", "BabyWipes", "BabyShampoo",
                  "DiaperCream", "BabyOil", "FeedingBottle", "PacifierX", "BabyVitD",
                  "TeethingGel", "BabySoap"],
    "Medical Devices": ["GlucoMeter", "PressureMonitor", "ThermoDigital", "PulseOximeter",
                        "NebulizerX", "HeatingPad", "KneeSupport", "WristBrace",
                        "WalkingCane", "FirstAidKit"],
}
FORMS = ["Tablets", "Capsules", "Syrup", "Cream", "Drops", "Spray", "Gel", "Sachets", "Pack", "Bottle"]
STRENGTHS = ["5mg", "10mg", "20mg", "50mg", "100mg", "250mg", "500mg", ""]

SUPPLIERS = [
    # supplier_id, name, mean lead days, lead sd, fill-rate reliability
    ("SUP01", "Nile Pharma Distribution", 3.0, 0.8, 0.97),
    ("SUP02", "Delta Medical Supply", 4.0, 1.2, 0.95),
    ("SUP03", "Cairo Health Logistics", 2.5, 0.7, 0.98),
    ("SUP04", "MedBridge Egypt", 5.0, 1.8, 0.92),
    ("SUP05", "PharmaLink Trading", 3.5, 1.0, 0.96),
    ("SUP06", "Gulf Care Imports", 7.0, 2.4, 0.90),
    ("SUP07", "Alexandria Drug Co.", 4.5, 1.5, 0.94),
    ("SUP08", "Sina Medical Group", 6.0, 2.0, 0.91),
]

FIRST = ["Ahmed", "Sara", "Omar", "Nour", "Karim", "Mona", "Youssef", "Hana", "Tarek",
         "Dalia", "Mostafa", "Rana", "Khaled", "Aya", "Sherif", "Layla", "Amr", "Farida",
         "Hossam", "Mariam", "Adel", "Salma", "Wael", "Dina"]
LAST = ["Hassan", "Ibrahim", "Mahmoud", "Ali", "Samy", "Nasser", "Farouk", "Aziz",
        "Rashad", "Gaber", "Soliman", "Hamdy", "Osman", "Fathy", "Zaki", "Mansour",
        "Shoukry", "Adel", "Reda", "Kamel", "Naguib", "Wahba", "Saber", "Lotfy"]


def build_reference():
    branches = pd.DataFrame(BRANCHES, columns=["branch_id", "branch_name", "area",
                                               "traffic_multiplier", "monthly_opex_usd", "opened_date"])
    suppliers = pd.DataFrame(SUPPLIERS, columns=["supplier_id", "supplier_name",
                                                 "mean_lead_days", "lead_sd_days", "reliability"])
    rows, sku_n = [], 0
    for cat, (share, mean_price, margin, n_sku, cover) in CATEGORIES.items():
        stems = BRAND_STEMS[cat]
        for i in range(n_sku):
            sku_n += 1
            price = float(np.round(rng.lognormal(np.log(mean_price), 0.45), 2))
            m = float(np.clip(rng.normal(margin, 0.04), 0.05, 0.65))
            cost = float(np.round(price * (1 - m), 2))
            name = stems[i % len(stems)]
            strength = rng.choice(STRENGTHS) if cat in ("Prescription", "Chronic Care", "OTC") else ""
            form = rng.choice(FORMS)
            rows.append({
                "sku": f"SKU{sku_n:04d}",
                "product_name": " ".join(x for x in [name, strength, form] if x),
                "category": cat,
                "supplier_id": rng.choice(suppliers["supplier_id"]),
                "list_price_usd": price,
                "unit_cost_usd": cost,
                "shelf_life_months": int(rng.choice([12, 18, 24, 24, 36])),
                "target_cover_days": cover,
                # Zipf-like demand weight inside the category
                "demand_weight": float(1.0 / (i + 1) ** 0.55),
            })
    products = pd.DataFrame(rows)

    staff_rows, sid = [], 0
    for b in branches["branch_id"]:
        for role, count in [("Pharmacist", 3), ("Senior Pharmacist", 1), ("Pharmacy Assistant", 2)]:
            for _ in range(count):
                sid += 1
                staff_rows.append({
                    "staff_id": f"STF{sid:03d}",
                    "staff_name": f"{FIRST[(sid - 1) % 24]} {LAST[(sid * 7) % 24]}",
                    "role": role,
                    "branch_id": b,
                    "hire_year": int(rng.integers(2016, 2025)),
                    "skill_factor": float(np.round(rng.normal(1.0, 0.07), 3)),
                })
    staff = pd.DataFrame(staff_rows)
    return branches, suppliers, products, staff


MONTH_FACTOR = np.array([1.08, 0.94, 1.00, 0.98, 1.02, 1.05, 1.03, 1.00, 1.06, 1.08, 1.10, 1.14])
DOW_FACTOR = np.array([1.05, 1.00, 1.00, 1.06, 0.82, 1.12, 1.08])  # Mon..Sun, Fri low, Sat high
HOUR_WEIGHTS = np.zeros(24)
for h, w in [(8, 2), (9, 4), (10, 6), (11, 7), (12, 9), (13, 10), (14, 8), (15, 6),
             (16, 6), (17, 7), (18, 9), (19, 12), (20, 13), (21, 11), (22, 8), (23, 4)]:
    HOUR_WEIGHTS[h] = w
HOUR_WEIGHTS = HOUR_WEIGHTS / HOUR_WEIGHTS.sum()

# Branch category-mix tilts (multipliers on base category shares)
BRANCH_TILT = {
    "BR01": {"Vitamins & Supplements": 1.25, "Personal Care": 1.2, "Medical Devices": 1.15},
    "BR02": {"Chronic Care": 1.15, "Prescription": 1.1},
    "BR03": {"Personal Care": 1.25, "Vitamins & Supplements": 1.15, "Baby Care": 1.1},
    "BR04": {"Chronic Care": 1.2, "Medical Devices": 1.1},
    "BR05": {"Personal Care": 1.45, "Vitamins & Supplements": 1.35, "Baby Care": 0.7},
    "BR06": {"Baby Care": 1.35, "OTC": 1.2, "Personal Care": 0.8},
}
# Seasonal category tilts by month (1-12)
def seasonal_tilt(cat, month):
    if cat == "OTC" and month in (12, 1, 2):
        return 1.35  # cold & flu season
    if cat == "Vitamins & Supplements" and month in (1, 9):
        return 1.3
    if cat == "Personal Care" and month in (6, 7, 8):
        return 1.3  # sunscreen / summer care
    if cat == "Baby Care" and month in (9, 10):
        return 1.15
    return 1.0


def generate_sales(branches, products, staff):
    cats = list(CATEGORIES)
    base_share = np.array([CATEGORIES[c][0] for c in cats], dtype=float)
    prod_by_cat = {c: products[products.category == c] for c in cats}
    cat_sku_idx = {c: prod_by_cat[c].index.to_numpy() for c in cats}
    cat_sku_p = {}
    for c in cats:
        w = prod_by_cat[c]["demand_weight"].to_numpy(dtype=float)
        cat_sku_p[c] = w / w.sum()
    price = products["list_price_usd"].to_numpy()
    cost = products["unit_cost_usd"].to_numpy()
    sku_arr = products["sku"].to_numpy()
    cat_arr = products["category"].to_numpy()

    pharmacists = {b: staff[(staff.branch_id == b) & (staff.role != "Pharmacy Assistant")]
                   for b in branches["branch_id"]}
    # Repeat-customer pool with skewed visit frequency
    n_customers = 60000
    cust_w = 1.0 / (np.arange(1, n_customers + 1) ** 0.45)
    cust_w = cust_w / cust_w.sum()
    rng.shuffle(cust_w)

    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    records = []
    txn_n = 0
    for _, br in branches.iterrows():
        pharm = pharmacists[br.branch_id]
        pharm_ids = pharm["staff_id"].to_numpy()
        pharm_skill = pharm["skill_factor"].to_numpy()
        pharm_p = pharm_skill / pharm_skill.sum()
        for d in dates:
            month, dow = d.month, d.dayofweek
            trend = 1.0 + 0.006 * (month - 1)  # ~+6.6% across the year
            lam = 62 * br.traffic_multiplier * MONTH_FACTOR[month - 1] * DOW_FACTOR[dow] * trend
            n_baskets = rng.poisson(lam)
            if n_baskets == 0:
                continue
            shares = base_share.copy()
            for i, c in enumerate(cats):
                shares[i] *= BRANCH_TILT.get(br.branch_id, {}).get(c, 1.0) * seasonal_tilt(c, month)
            shares = shares / shares.sum()
            hours = rng.choice(24, size=n_baskets, p=HOUR_WEIGHTS)
            minutes = rng.integers(0, 60, size=n_baskets)
            pharm_idx = rng.choice(len(pharm_ids), size=n_baskets, p=pharm_p)
            identified = rng.random(n_baskets) < 0.64
            customers = rng.choice(n_customers, size=n_baskets, p=cust_w)
            for i in range(n_baskets):
                txn_n += 1
                skill = pharm_skill[pharm_idx[i]]
                basket_size = int(np.clip(rng.choice([1, 2, 3, 4, 5, 6],
                                        p=[0.30, 0.32, 0.20, 0.10, 0.05, 0.03]) +
                                        (1 if rng.random() < (skill - 1) * 1.5 else 0), 1, 7))
                chosen_cats = rng.choice(len(cats), size=basket_size, p=shares)
                cust_id = f"CUS{customers[i] + 1:05d}" if identified[i] else ""
                loyalty = bool(identified[i] and rng.random() < 0.45)
                ts = f"{d.date()} {hours[i]:02d}:{minutes[i]:02d}:00"
                pay = rng.choice(["Cash", "Card", "Mobile Wallet"], p=[0.46, 0.41, 0.13])
                for ci in chosen_cats:
                    c = cats[ci]
                    pi = rng.choice(cat_sku_idx[c], p=cat_sku_p[c])
                    qty = int(rng.choice([1, 2, 3], p=[0.82, 0.14, 0.04]))
                    # Discounts: promotions more common in front-shop categories
                    promo_p = {"Vitamins & Supplements": 0.22, "Personal Care": 0.25,
                               "Baby Care": 0.15, "OTC": 0.10, "Medical Devices": 0.08,
                               "Prescription": 0.03, "Chronic Care": 0.05}[c]
                    disc = 0.0
                    if rng.random() < promo_p:
                        disc = float(rng.choice([0.05, 0.10, 0.15, 0.20, 0.25],
                                                p=[0.3, 0.35, 0.2, 0.1, 0.05]))
                    if loyalty:
                        disc = min(disc + 0.03, 0.30)
                    gross = price[pi] * qty
                    net = gross * (1 - disc)
                    returned = bool(rng.random() < 0.018)
                    records.append((
                        f"TXN{txn_n:07d}", ts, br.branch_id, pharm_ids[pharm_idx[i]],
                        cust_id, sku_arr[pi], cat_arr[pi], qty,
                        round(float(price[pi]), 2), round(float(gross), 2),
                        round(float(disc), 3), round(float(net), 2),
                        round(float(cost[pi] * qty), 2),
                        int(returned), pay, int(loyalty),
                    ))
    cols = ["transaction_id", "timestamp", "branch_id", "staff_id", "customer_id",
            "sku", "category", "quantity", "unit_price_usd", "gross_amount_usd",
            "discount_rate", "net_amount_usd", "cost_amount_usd", "returned",
            "payment_method", "loyalty_member"]
    sales = pd.DataFrame.from_records(records, columns=cols)
    # Net revenue/profit exclude returned lines
    sales["revenue_usd"] = np.where(sales.returned == 1, 0.0, sales.net_amount_usd)
    sales["cogs_usd"] = np.where(sales.returned == 1, 0.0, sales.cost_amount_usd)
    sales["gross_profit_usd"] = (sales.revenue_usd - sales.cogs_usd).round(2)
    return sales


def generate_inventory(branches, products, sales):
    s = sales[sales.returned == 0].copy()
    s["month"] = pd.to_datetime(s["timestamp"]).dt.to_period("M").astype(str)
    demand = (s.groupby(["branch_id", "sku", "month"])["quantity"].sum()
              .rename("units_sold").reset_index())
    months = [f"2025-{m:02d}" for m in range(1, 13)]
    grid = pd.MultiIndex.from_product([branches.branch_id, products.sku, months],
                                      names=["branch_id", "sku", "month"]).to_frame(index=False)
    inv = grid.merge(demand, how="left").fillna({"units_sold": 0})
    inv = inv.merge(products[["sku", "category", "unit_cost_usd", "target_cover_days",
                              "demand_weight"]], on="sku", how="left")
    daily = inv.units_sold / 30.0
    cover_noise = rng.lognormal(0, 0.45, len(inv))
    inv["closing_stock_units"] = np.round(daily * inv.target_cover_days * cover_noise
                                          + rng.poisson(2, len(inv))).astype(int)
    eff_cover = np.where(daily > 0, inv.closing_stock_units / np.maximum(daily, 0.01), 90)
    stockout_lam = np.clip((24 - eff_cover) * 0.22, 0, 7)
    # Slow movers with no demand still occasionally stock out on the odd request
    stockout_lam = np.where(inv.units_sold == 0, 0.15, stockout_lam)
    inv["stockout_days"] = np.clip(rng.poisson(stockout_lam), 0, 15)
    # Near-expiry share is higher for slow-moving SKUs
    slow = 1.0 / (1.0 + inv.units_sold / 8.0)
    near_pct = np.clip(rng.normal(0.015 + 0.10 * slow, 0.02), 0, 0.45)
    inv["near_expiry_units"] = np.round(inv.closing_stock_units * near_pct).astype(int)
    inv["expired_writeoff_units"] = np.round(
        inv.near_expiry_units * rng.uniform(0.10, 0.40, len(inv))).astype(int)
    inv["stock_value_usd"] = (inv.closing_stock_units * inv.unit_cost_usd).round(2)
    inv["near_expiry_value_usd"] = (inv.near_expiry_units * inv.unit_cost_usd).round(2)
    inv["writeoff_value_usd"] = (inv.expired_writeoff_units * inv.unit_cost_usd).round(2)
    inv["reorder_point_units"] = np.round(daily * 10 + 3).astype(int)
    return inv[["month", "branch_id", "sku", "category", "units_sold",
                "closing_stock_units", "reorder_point_units", "stockout_days",
                "near_expiry_units", "expired_writeoff_units", "stock_value_usd",
                "near_expiry_value_usd", "writeoff_value_usd"]]


def generate_purchase_orders(branches, suppliers):
    rows, n = [], 0
    for _, br in branches.iterrows():
        for _, sup in suppliers.iterrows():
            for month in range(1, 13):
                for _ in range(rng.choice([1, 2], p=[0.45, 0.55])):
                    n += 1
                    order_day = int(rng.integers(1, 26))
                    order_date = pd.Timestamp(2025, month, order_day)
                    promised = int(round(sup.mean_lead_days))
                    actual = int(max(1, round(rng.normal(sup.mean_lead_days, sup.lead_sd_days))))
                    fill = float(np.clip(rng.normal(sup.reliability, 0.035), 0.70, 1.0))
                    value = float(np.round(rng.lognormal(np.log(5200 * br.traffic_multiplier), 0.45), 2))
                    rows.append({
                        "po_id": f"PO{n:05d}", "branch_id": br.branch_id,
                        "supplier_id": sup.supplier_id,
                        "order_date": str(order_date.date()),
                        "promised_lead_days": promised,
                        "actual_lead_days": actual,
                        "delivery_date": str((order_date + pd.Timedelta(days=actual)).date()),
                        "on_time": int(actual <= promised + 1),
                        "fill_rate": round(fill, 3),
                        "order_value_usd": value,
                    })
    return pd.DataFrame(rows)


def main():
    os.makedirs(RAW, exist_ok=True)
    branches, suppliers, products, staff = build_reference()
    sales = generate_sales(branches, products, staff)
    inventory = generate_inventory(branches, products, sales)
    pos = generate_purchase_orders(branches, suppliers)
    branches.to_csv(os.path.join(RAW, "branches.csv"), index=False)
    suppliers.to_csv(os.path.join(RAW, "suppliers.csv"), index=False)
    products.to_csv(os.path.join(RAW, "products.csv"), index=False)
    staff.to_csv(os.path.join(RAW, "staff.csv"), index=False)
    sales.to_csv(os.path.join(RAW, "sales_lines.csv"), index=False)
    inventory.to_csv(os.path.join(RAW, "inventory_monthly.csv"), index=False)
    pos.to_csv(os.path.join(RAW, "purchase_orders.csv"), index=False)
    print(f"sales lines={len(sales):,} baskets={sales.transaction_id.nunique():,} "
          f"revenue=${sales.revenue_usd.sum():,.0f} inventory rows={len(inventory):,} POs={len(pos):,}")


if __name__ == "__main__":
    main()
