"""Generate the sample ISV star-schema CSV files for the Fabric workshop.

Produces:
  data/date_dimension.csv  - Date dimension for calendar year 2024
  data/sales_fact.csv      - Sales fact table referencing DateKey

The fact table intentionally includes a few "messy" columns
(inconsistent Region casing, a Status column with Cancelled rows, and a
non-pre-computed NetSalesAmount) so learners have something meaningful to
clean up in the Dataflow Gen2 transformation module.
"""
import csv
import os
import random
from datetime import date, timedelta

random.seed(42)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Date dimension - full calendar year 2024
# ---------------------------------------------------------------------------
MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]
DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday",
             "Saturday", "Sunday"]

date_rows = []
d = date(2024, 1, 1)
end = date(2024, 12, 31)
while d <= end:
    quarter = (d.month - 1) // 3 + 1
    # Fiscal year starts in July (common ISV pattern)
    if d.month >= 7:
        fiscal_year = d.year + 1
        fiscal_quarter = (d.month - 7) // 3 + 1
    else:
        fiscal_year = d.year
        fiscal_quarter = (d.month + 5) // 3 + 1
    dow = d.weekday()  # Monday=0
    date_rows.append({
        "DateKey": d.strftime("%Y%m%d"),
        "Date": d.isoformat(),
        "Day": d.day,
        "Month": d.month,
        "MonthName": MONTH_NAMES[d.month - 1],
        "Quarter": f"Q{quarter}",
        "Year": d.year,
        "DayOfWeek": dow + 1,
        "DayName": DAY_NAMES[dow],
        "IsWeekend": "TRUE" if dow >= 5 else "FALSE",
        "FiscalYear": fiscal_year,
        "FiscalQuarter": f"FQ{fiscal_quarter}",
    })
    d += timedelta(days=1)

date_fields = ["DateKey", "Date", "Day", "Month", "MonthName", "Quarter",
               "Year", "DayOfWeek", "DayName", "IsWeekend", "FiscalYear",
               "FiscalQuarter"]

with open(os.path.join(DATA_DIR, "date_dimension.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=date_fields)
    w.writeheader()
    w.writerows(date_rows)

# ---------------------------------------------------------------------------
# Sales fact - references DateKey from the date dimension
# ---------------------------------------------------------------------------
PRODUCTS = {
    101: ("Analytics Starter",      29.00),
    102: ("Analytics Pro",          79.00),
    103: ("Analytics Enterprise",  199.00),
    104: ("Data Connector Pack",    15.00),
    105: ("Premium Support",       120.00),
    106: ("Embedded Dashboards",    49.00),
}
# Intentionally inconsistent casing / spacing to clean up in Dataflow Gen2
REGIONS = ["North America", "north america", "EMEA", "emea ", "APAC", "apac",
           "LATAM", " latam"]
CHANNELS = ["Direct", "Partner", "Marketplace"]
STATUSES = ["Completed", "Completed", "Completed", "Completed", "Cancelled"]

date_keys = [r["DateKey"] for r in date_rows]

fact_fields = ["SalesKey", "DateKey", "ProductKey", "ProductName", "CustomerKey",
               "Region", "Channel", "Status", "Quantity", "UnitPrice",
               "DiscountAmount", "GrossSalesAmount"]

fact_rows = []
for i in range(1, 2001):
    dk = random.choice(date_keys)
    pk = random.choice(list(PRODUCTS.keys()))
    pname, price = PRODUCTS[pk]
    qty = random.randint(1, 25)
    gross = round(price * qty, 2)
    discount = round(gross * random.choice([0, 0, 0.05, 0.1, 0.15]), 2)
    fact_rows.append({
        "SalesKey": i,
        "DateKey": dk,
        "ProductKey": pk,
        "ProductName": pname,
        "CustomerKey": random.randint(5000, 5199),
        "Region": random.choice(REGIONS),
        "Channel": random.choice(CHANNELS),
        "Status": random.choice(STATUSES),
        "Quantity": qty,
        "UnitPrice": price,
        "DiscountAmount": discount,
        "GrossSalesAmount": gross,
    })

with open(os.path.join(DATA_DIR, "sales_fact.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fact_fields)
    w.writeheader()
    w.writerows(fact_rows)

print(f"Wrote {len(date_rows)} rows to date_dimension.csv")
print(f"Wrote {len(fact_rows)} rows to sales_fact.csv")
