# Reflection
# 1. I would use Python to apply the same filter and export steps to many CSV
#    files automatically. In Excel, I could inspect a one-off file, adjust a
#    filter, or make a quick chart and see the results as I work.
#
# 2. A shipping team could log when each order is handed to the carrier.
#    Append mode adds each handoff to the end of the file and keeps the earlier
#    entries, so staff can check the shipment history when a customer calls.

import csv
from datetime import datetime
from decimal import Decimal

# Exercise 1: The supplied CSV has product, price, and quantity columns and 12 orders.
sales_path = "data/sales.csv"

# Exercise 2: Read and print raw rows
with open(sales_path, newline="", encoding="utf-8") as sales_file:
    reader = csv.reader(sales_file)
    for row in reader:
        print(row)
