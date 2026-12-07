import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

# ==================================================
# EXCERSISE 1
# ==================================================
revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()

revenue_by_region = revenue_by_region.sort_values(
    by="revenue", ascending=False
)

print(revenue_by_region)

plt.figure(figsize=(8, 5))
plt.bar(revenue_by_region["region"], revenue_by_region["revenue"],
        color="steelblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

top_region = revenue_by_region.iloc[0]
print(f"Top region: {top_region['region']} "
      f"with ${top_region['revenue']:,.2f} in revenue.")

# ==================================================
# EXERCISE 2
# ==================================================

df['month'] = df['order_date'].dt.month

monthly_revenue = df.groupby('month')['revenue'].sum().reset_index()

monthly_revenue = monthly_revenue.set_index('month').reindex(range(1, 13), fill_value=0).reset_index()

print(monthly_revenue)

plt.figure(figsize=(9, 5))
plt.plot(monthly_revenue['month'], monthly_revenue['revenue'],
         marker='o', color='darkgreen')

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak = monthly_revenue.loc[monthly_revenue['revenue'].idxmax()]
average_revenue = monthly_revenue['revenue'].mean()
percentage_above = ((peak['revenue'] - average_revenue) / average_revenue) * 100

print(f"Peak month: {int(peak['month'])}")
print(f"Peak revenue: ${peak['revenue']:,.2f}")
print(f"Percentage above average: {percentage_above:.2f}%")

# ==================================================
#EXERCISE 3
# ==================================================

median_revenue = df['revenue'].median()
mean_revenue = df['revenue'].mean()

print(f"Median order revenue: ${median_revenue:,.2f}")
print(f"Mean order revenue: ${mean_revenue:,.2f}")

plt.figure(figsize=(8, 5))
plt.hist(df['revenue'], bins=20, color='skyblue', edgecolor='black')

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# The distribution is right-skewed because the mean ($409.32) is a lot higher than the median ($144.99). A business analyst should use the median to describe a typical order because it is less affected by unusually large orders.

# ==================================================
# EXERCISE 4
# Business question: Which product categories generate the most revenue?
# ==================================================

category_revenue = df.groupby('product_category')['revenue'].sum().reset_index()

category_revenue = category_revenue.sort_values(
    by='revenue', ascending=False
)

print(category_revenue)


plt.figure(figsize=(9, 5))
plt.bar(category_revenue['product_category'],
        category_revenue['revenue'], color='coral')

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30, ha='right')

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# A bar chart is better because it makes comparing revenue across different product categories easy.

# ==================================================
# EXERCISE 5
# ==================================================
plt.figure(figsize=(8, 5))

sns.barplot(data=revenue_by_region,
            x='region',
            y='revenue',
            hue='region',
            palette='Set2',
            legend=False)

plt.title("Revenue by Region — Seaborn")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Seaborn has built-in color palettes and makes it easier to create visual charts with less code.

# EXERCISE 6
region_summary = df.groupby('region').agg(
    total_revenue=('revenue', 'sum'),
    order_count=('order_id', 'count')
).reset_index()


region_summary['average_order_value'] = (
    region_summary['total_revenue'] / region_summary['order_count']
)

print(region_summary)


most_orders = region_summary.loc[region_summary['order_count'].idxmax()]


highest_aov = region_summary.loc[
    region_summary['average_order_value'].idxmax()
]

print(f"Most orders: {most_orders['region']} "
      f"({most_orders['order_count']} orders)")

print(f"Highest average order value: {highest_aov['region']} "
      f"(${highest_aov['average_order_value']:,.2f})")

# South had the most orders with 1,465 orders, and North had the highest average order value at $454.00.

#REFLECTIONS

# 1. They could state the key finding because the titles say what's being compared and the labels explain the data.

# 2. # 2. South generated $605,454.95 in revenue, the highest of all regions. December generated $199,684.11, which was 26.48% above average monthly revenue. The median order revenue was $144.99, while the mean was $409.32, showing that the distribution is right-skewed.

# 3. I found grouping and aggregating data manageable, but understanding how to calculate percentages and create different chart types took more practice. I also learned how Seaborn can make charts easier to style. I want to practice interpreting results and explaining findings clearly.