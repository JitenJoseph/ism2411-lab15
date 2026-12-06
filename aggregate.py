# Self-Assessment Questions

# 1. The four charts use the correct chart types, descriptive titles and labeled axes. These features make the main findings easy to identify.

# 2. The South generated $605,454.95 in revenue, which was 28.61% more than the average regional revenue. December generated $199,684.11 in revenue, which was 26.48% more than the average monthly revenue. The mean order size was $409.32, compared to a median of $144.99, showing that larger orders increase the average.

# 3. Choosing the appropriate chart type and interpreting the distribution of order sizes required the most consideration. This lab helped me understand how to communicate business findings through charts and numbers.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv("data/clean_sales.csv")
os.makedirs("charts", exist_ok=True)

# Exercise 1: Revenue by region
# Which region generates the most revenue?

region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

print(region_revenue)

# The South generated the highest revenue at $605,454.95.


# Exercise 2: Monthly revenue trend
# Which month generates the highest revenue?

df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue.index, monthly_revenue.values, marker="o", color="green")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly_revenue.idxmax()
percent_above_average = (monthly_revenue.max() / monthly_revenue.mean() - 1) * 100

print("Peak month:", peak_month)
print("Percentage above average:", round(percent_above_average, 2))

# December generated the highest monthly revenue at $199,684.11,
# which was 26.48% above the monthly average.


# Exercise 3: Order size distribution
# How are order revenues distributed?

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Mean order size:", round(df["revenue"].mean(), 2))
print("Median order size:", round(df["revenue"].median(), 2))

# The distribution is right-skewed, with a mean of $409.32
# and a median of $144.99. The median better represents a
# typical order because large orders increase the mean.


# Exercise 4: Custom business question
# Which product category generates the most revenue?

category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(category_revenue.index, category_revenue.values, color="teal")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print(category_revenue)

# A bar chart makes it easy to compare revenue across product categories.
# Electronics generated the most revenue at $622,376.87.


# Exercise 5: Seaborn version of Exercise 1
# Which region generates the most revenue?

plt.figure(figsize=(8, 5))
sns.barplot(data=region_revenue, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn allows the column names to be passed directly
# into the chart instead of passing separate Series.


# Exercise 6: Multiple aggregations

region_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print(region_summary)

# The South has the most orders at 1,465.
# The North has the highest average order value at $454.00.


# Exercise 7: Notebook tidy-up
# Section comments and business questions are included before each chart.

print("Lab 15 complete. All four charts saved.")