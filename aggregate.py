import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Exercise 1

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

revenue_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print("\nExercise 1")
print(revenue_region)

plt.figure(figsize=(8, 5))
plt.bar(revenue_region["region"], revenue_region["revenue"])
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
plt.show()

top_region = revenue_region.iloc[0]

print(
    f"{top_region['region']} had the highest total revenue "
    f"at ${top_region['revenue']:,.2f}."
)


# Exercise 2

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

print("\nExercise 2")
print(monthly_revenue)

plt.figure(figsize=(8, 5))
plt.plot(
    monthly_revenue.index,
    monthly_revenue.values,
    marker="o"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_monthly_revenue = monthly_revenue.mean()

percent_above_average = (
    (peak_revenue - average_monthly_revenue)
    / average_monthly_revenue
    * 100
)

print(
    f"Month {peak_month} had the highest revenue at "
    f"${peak_revenue:,.2f}, which was "
    f"{percent_above_average:.1f}% above the monthly average."
)


# Exercise 3

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("\nExercise 3")
print("Mean order size:", mean_order)
print("Median order size:", median_order)

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20)
plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

if mean_order > median_order:
    print(
        "The distribution is right-skewed. "
        "The median is more representative because large orders pull the mean upward."
    )
elif mean_order < median_order:
    print(
        "The distribution is left-skewed. "
        "The median may better represent a typical order."
    )
else:
    print(
        "The distribution is approximately symmetric, "
        "so the mean and median give similar information."
    )


# Exercise 4

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nExercise 4")
print(category_revenue)

# A bar chart works well because it compares revenue across categories.
plt.figure(figsize=(8, 5))
category_revenue.plot(kind="bar")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()


# Exercise 5

plt.figure(figsize=(8, 5))
sns.barplot(
    data=revenue_region,
    x="region",
    y="revenue"
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.show()

# Seaborn makes the chart look polished with less manual formatting.


# Exercise 6

region_summary = (
    df.groupby("region")
    .agg(
        total_revenue=("revenue", "sum"),
        order_count=("revenue", "count")
    )
)

region_summary["average_order_value"] = (
    region_summary["total_revenue"]
    / region_summary["order_count"]
)

print("\nExercise 6")
print(region_summary)

most_orders_region = region_summary["order_count"].idxmax()
highest_aov_region = region_summary["average_order_value"].idxmax()

print("Region with most orders:", most_orders_region)
print("Region with highest average order value:", highest_aov_region)


# Exercise 7

# Each chart section is separated and labeled by exercise number.

