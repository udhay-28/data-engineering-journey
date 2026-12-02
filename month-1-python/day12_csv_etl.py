# Day 12: End-to-End CSV ETL Pipeline
# Concepts: csv.DictReader, data cleaning, fault-tolerant casting, aggregation, csv.DictWriter

import csv

city_revenue = {}

# 1. EXTRACT & TRANSFORM: Read messy CSV, clean text, cast safely, and aggregate
with open("raw_sales.csv", mode="r", newline="") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["city"] = row["city"].strip().upper()
        try:
            row["amount"] = int(row["amount"])
        except ValueError:
            row["amount"] = 0

        if row["amount"] > 0:
            city_revenue[row["city"]] = city_revenue.get(row["city"], 0) + row["amount"]

# 2. LOAD: Write aggregated results to a clean output CSV
with open("city_revenue.csv", mode="w", newline="") as out_file:
    writer = csv.DictWriter(out_file, fieldnames=["city", "total_revenue"])
    writer.writeheader()
    for city, total in city_revenue.items():
        writer.writerow({"city": city, "total_revenue": total})

print("ETL Complete. Output written to city_revenue.csv:", city_revenue)
    