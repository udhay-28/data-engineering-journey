# Day 11: Fault-Tolerant In-Memory ETL Pipeline
# Concepts: String normalization, safe type casting, filtering, and aggregation

raw_sales = [
    {"city": "  madurai ", "amount": "800"},
    {"city": "CHENNAI", "amount": "bad"},
    {"city": "madurai", "amount": "450"},
    {"city": "  chennai  ", "amount": "1200"},
    {"city": "MADURAI  ", "amount": "-200"}
]

city_revenue = {}

for r in raw_sales:
    r["city"] = r["city"].strip().upper()

    try:
        r["amount"] = int(r["amount"])
    except ValueError:
        r["amount"] = 0

    if r["amount"] > 0:
        city_revenue[r["city"]] = city_revenue.get(r["city"], 0) + r["amount"]

print("Cleaned City Revenue:", city_revenue)