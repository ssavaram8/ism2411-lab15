
# Self-Assessment Questions:
# 1. I think if someone were to look at my four charts, they would be able to easily understand the information presented. 
# The line graph and bar graphs show the data in a digestible way, making it easier to identify patterns, compare values, 
# and understand the information. 

# 2. 
# The South produced the most revenue. 
# Monthly revenue was the highest in December.
# The distribution of order sizes was skewed to the right.

# 3. What felt most difficult about this assignment was the data cleaning and preparation. I got confused with the data types. 
# 


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Exercise 1: Q1: Revenue by region") #!!!

DATA_FILE = "data/clean_sales.csv" 
df = pd.read_csv(DATA_FILE, parse_dates=["order_date"])

print(df.head())
print(df.groupby("region")["revenue"].sum().reset_index())

df["month"] = df["order_date"].dt.month
print(df["month"])

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"] = by_region["revenue"] / by_region["order_id"]

print(by_region.sort_values("aov", ascending=False))

by_region = (df.groupby("region")["revenue"].sum().reset_index().sort_values("revenue", ascending=False))

print(by_region)

plt.figure(figsize = (10, 5))
plt.bar(by_region["region"], by_region["revenue"], color = "#fb24a8")
plt.xlabel("region")
plt.ylabel("revenue ($)")
plt.title("revenue by region")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()
plt.show()

print("Exercise 2: Q2: Monthly revenue trend") #!!!

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker = "o", linewidth = 2, color = "#fbd724")
plt.xlabel("month")
plt.ylabel("revenue ($)")
plt.title("monthly revenue trend")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_revenue_trend.png", dpi = 150)
plt.close()
plt.show()

print("Exercise 3: Q3: Order size distribution") #!!!

plt.hist(df["revenue"], bins=20, color="#48d122")

plt.title("Distribution of Revenue")
plt.xlabel("Revenue ($)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)

print(f"Median Order Size (qty): {df['quantity_sold'].median()}")
print(f"Mean Order Size (qty): {round(df['quantity_sold'].mean(), 2)}")

print("Exercise 4: Q4: Your own business question") #!!!

quantity_by_category = df.groupby("product_category")["quantity_sold"].sum().sort_values(ascending=False).reset_index()

plt.figure(figsize=(10, 6))

plt.bar(quantity_by_category["product_category"], quantity_by_category["quantity_sold"], color="#42d0ff")

plt.title("Total Quantity Sold by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Quantity Sold")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

print("Exercise 5: Q5: Seaborn version") #!!!

average_order = df.groupby("region")["revenue"].mean()
average_order = average_order.sort_values(ascending=False)

plt.figure(figsize=(9, 5))

sns.barplot(x=average_order.index, y=average_order.values, color="#e436ff", errorbar=None)

plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")

plt.tight_layout()
plt.savefig("charts/q5_seaborn_version.png", dpi=150)
plt.show()

print("Exercise 6: Q6: Multiple aggregations") #!!!

region_summary = df.groupby("region").agg(total_revenue=("revenue", "sum"), order_count=("revenue", "count"))
region_summary["average_order_value"] = (region_summary["total_revenue"] / region_summary["order_count"])

print(region_summary)

print("Exercise 7: Q7: Notebook tidy-up") #!!! This course does not require Jupyter Notebook according to instructor.