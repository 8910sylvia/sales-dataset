# Sample Sales Dataset
sales_data = [
    {"Product": "Laptop", "Units_Sold": 20, "Price": 50000},
    {"Product": "Mouse", "Units_Sold": 150, "Price": 500},
    {"Product": "Keyboard", "Units_Sold": 90, "Price": 1200},
    {"Product": "Monitor", "Units_Sold": 35, "Price": 12000},
    {"Product": "Headphones", "Units_Sold": 70, "Price": 2000},
]



# Calculate total sales per product
for item in sales_data:
    item["Revenue"] = item["Units_Sold"] * item["Price"]

# Total sales
total_sales = sum(item["Revenue"] for item in sales_data)

# Best-selling product by revenue
best_by_revenue = max(sales_data, key=lambda x: x["Revenue"])

# Best-selling product by units sold
best_by_units = max(sales_data, key=lambda x: x["Units_Sold"])


print("==== SALES REPORT ====\n")

print(f"Total Sales: ₹{total_sales:,}")

print("\nBest Selling Product (Revenue):")
print(f"{best_by_revenue['Product']} → ₹{best_by_revenue['Revenue']:,}")

print("\nBest Selling Product (Units Sold):")
print(f"{best_by_units['Product']} → {best_by_units['Units_Sold']} units")

print("\n--- Detailed Product Breakdown ---")
for item in sales_data:
    print(f"{item['Product']}: Units = {item['Units_Sold']}, Revenue = ₹{item['Revenue']:,}")
