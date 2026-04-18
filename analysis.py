# ============================================================
# E-Commerce Customer Purchase Analysis
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

# Setup 
os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("customers.csv")

# 1. Load & Preview 
print("=" * 50)
print("DATASET PREVIEW")
print("=" * 50)
print(df.head())
print(f"\nShape: {df.shape[0]} rows × {df.shape[1]} columns")
print("\nData Types:\n", df.dtypes)
print("\nBasic Stats:\n", df.describe())

# 2. Feature Engineering 
df["total_purchase"] = df["quantity"] * df["price"]
print("\n" + "=" * 50)
print("AFTER ADDING total_purchase COLUMN")
print("=" * 50)
print(df.head())

# 3. Top Customers 
print("\n" + "=" * 50)
print("TOP CUSTOMERS BY TOTAL SPEND")
print("=" * 50)
top_customers = (
    df.groupby("customer_name")["total_purchase"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
top_customers.columns = ["Customer", "Total Spend (₹)"]
print(top_customers.head(5).to_string(index=False))

# 4. Product Popularity 
print("\n" + "=" * 50)
print("PRODUCT POPULARITY (by quantity sold)")
print("=" * 50)
product_pop = (
    df.groupby("product")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
product_pop.columns = ["Product", "Units Sold"]
print(product_pop.to_string(index=False))

# 5. City-wise Revenue 
print("\n" + "=" * 50)
print("CITY-WISE REVENUE")
print("=" * 50)
city_rev = (
    df.groupby("city")["total_purchase"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
city_rev.columns = ["City", "Revenue (₹)"]
print(city_rev.to_string(index=False))

# 6. Visualizations
colors = ["#4F8EF7", "#F7714F", "#4FC774", "#F7C44F", "#A44FF7"]

# --- Bar Chart: Product Sales ---
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(product_pop["Product"], product_pop["Units Sold"], color=colors[:len(product_pop)])
ax.set_title("Product Sales by Units Sold", fontsize=14, fontweight="bold")
ax.set_xlabel("Product")
ax.set_ylabel("Units Sold")
ax.yaxis.set_major_locator(mticker.MaxNLocator(integer=True))
plt.tight_layout()
plt.savefig("outputs/bar_product_sales.png", dpi=150)
plt.close()
print("\n✔ Saved: bar_product_sales.png")

# --- Pie Chart: City Sales Distribution ---
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(
    city_rev["Revenue (₹)"],
    labels=city_rev["City"],
    autopct="%1.1f%%",
    colors=colors[:len(city_rev)],
    startangle=140,
)
ax.set_title("City-wise Sales Distribution", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/pie_city_sales.png", dpi=150)
plt.close()
print("✔ Saved: pie_city_sales.png")

# --- Bar Chart: Top 5 Customers ---
top5 = top_customers.head(5)
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(top5["Customer"][::-1], top5["Total Spend (₹)"][::-1], color=colors[:5])
ax.set_title("Top 5 Customers by Spend", fontsize=14, fontweight="bold")
ax.set_xlabel("Total Spend (₹)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"₹{int(x):,}"))
plt.tight_layout()
plt.savefig("outputs/bar_top_customers.png", dpi=150)
plt.close()
print("✔ Saved: bar_top_customers.png")

print("\n All analysis complete!")
