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

# Exercise 5: Write orders over $100 to a new CSV
written_count = 0
with open("data/cleaned.csv", "w", newline="", encoding="utf-8") as cleaned_file:
    writer = csv.writer(cleaned_file)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for product, price, quantity, order_total in orders:
        if order_total > 100:
            writer.writerow([product, f"{price:.2f}", quantity, f"{order_total:.2f}"])
            written_count += 1

print(f"Wrote {written_count} of {len(orders)} orders to data/cleaned.csv")

# Exercise 6: Read fields by name with csv.DictReader
# I would use csv.reader for a short file with a fixed column order or no header.
# I would use csv.DictReader when named columns make the code easier to read.
dict_reader_revenue = Decimal("0.00")
with open(sales_path, newline="", encoding="utf-8") as sales_file:
    reader = csv.DictReader(sales_file)
    for row in reader:
        product = row["product"]
        price = Decimal(row["price"])
        quantity = int(row["quantity"])
        order_total = price * quantity
        dict_reader_revenue += order_total
        print(f"{product}: {quantity} units × ${price:.2f} = ${order_total:.2f}")

print(f"DictReader total revenue: ${dict_reader_revenue:.2f}")

# Exercise 7: Accumulate revenue by product and print it in alphabetical order
revenue_by_product = {}
with open(sales_path, newline="", encoding="utf-8") as sales_file:
    reader = csv.DictReader(sales_file)
    for row in reader:
        product = row["product"]
        order_total = Decimal(row["price"]) * int(row["quantity"])
        revenue_by_product[product] = revenue_by_product.get(product, 0) + order_total

for product in sorted(revenue_by_product):
    print(f"{product}: ${revenue_by_product[product]:.2f}")

# Exercise 8: Append one timestamped entry per run
timestamp = datetime.now().astimezone().isoformat(sep=" ", timespec="milliseconds")
with open("data/run_log.txt", "a", encoding="utf-8") as log_file:
    log_file.write(f"{timestamp} | Total revenue: ${total_revenue:.2f}\n")
