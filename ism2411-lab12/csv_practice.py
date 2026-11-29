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

# Exercise 3: Print the header separately
with open(sales_path, newline="", encoding="utf-8") as sales_file:
    reader = csv.reader(sales_file)
    header = next(reader)
    print(header)
    raw_orders = list(reader)
    for row in raw_orders:
        print(row)

# Exercise 4: Compute each order total and the overall revenue
orders = []
total_revenue = Decimal("0.00")
for product, price_text, quantity_text in raw_orders:
    price = Decimal(price_text)
    quantity = int(quantity_text)
    order_total = price * quantity
    total_revenue += order_total
    orders.append((product, price, quantity, order_total))
    print(f"{product}: {quantity} units × ${price:.2f} = ${order_total:.2f}")

print(f"Total revenue: ${total_revenue:.2f}")
