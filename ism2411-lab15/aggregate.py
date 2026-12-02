# Reflection Questions:
# 1. I believe that off first glance of each graph, anybody would be able to understand the findings without any prior knowledge. They're simple and easy to analyze.
# 2. Chart 1: The South region drove $544,217.93 in revenue. Chart 2: The 12th month, December, drove nearly $200,000 in revenue, which is 33.8% above the monthly average. Chart 3: The median order size is $141.49 and the average order size is $378.39.
# 3. Constructing each little piece of code for each graph was difficult and making sure each axis was correct and the correct data was being called from the clean_sales.csv file.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])
plt.rcParams["figure.figsize"] = (9, 5)
sns.set_theme(style="whitegrid")

print("--- Exercise 1 ---")
q1_df = (
    df.groupby("region", as_index=False)["revenue"]
    .sum()
    .sort_values(by="revenue", ascending=False)
)

fig, ax = plt.subplots()
bars = ax.bar(q1_df["region"], q1_df["revenue"], color="#2b6cb0")
ax.set_title("Total Revenue by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue ($)")
ax.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.close(fig)

top_region = q1_df.iloc[0]["region"]
top_region_rev = q1_df.iloc[0]["revenue"]
print(f"Top Region: {top_region} (${top_region_rev:,.2f})")

print("--- Exercise 2 ---")
df["month"] = df["order_date"].dt.month

q2_df = (
    df.groupby("month", as_index=False)["revenue"]
    .sum()
    .set_index("month")
    .reindex(range(1, 13), fill_value=0.0)
    .reset_index()
)

fig, ax = plt.subplots()
ax.plot(
    q2_df["month"],
    q2_df["revenue"],
    marker="o",
    linewidth=2,
    color="#1e4e8c",
)
ax.set_title("Monthly Revenue Trend")
ax.set_xlabel("Month")
ax.set_ylabel("Total Revenue ($)")
ax.set_xticks(range(1, 13))
ax.set_xticklabels(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
)
ax.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=300)
plt.close(fig)

peak_row = q2_df.loc[q2_df["revenue"].idxmax()]
peak_month = int(peak_row["month"])
peak_rev = peak_row["revenue"]
monthly_avg = q2_df["revenue"].mean()
pct_above_avg = ((peak_rev - monthly_avg) / monthly_avg * 100) if monthly_avg else 0.0
print(f"Peak Month: {peak_month} ({pct_above_avg:.1f}% above monthly average)")

print("--- Exercise 3 ---")
fig, ax = plt.subplots()
ax.hist(df["revenue"], bins=20, color="#3182ce", edgecolor="white")
ax.set_title("Distribution of Order Sizes (Revenue)")
ax.set_xlabel("Order Revenue ($)")
ax.set_ylabel("Number of Orders")
ax.ticklabel_format(style="plain", axis="x")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=300)
plt.close(fig)

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Median Order Size: ${median_order:,.2f} | Mean Order Size: ${mean_order:,.2f}")
# The distrubution is right-skewed, this means that analysts typically favor using medians.

print("--- Exercise 4 ---")
# Question: Which product category brings in the highest total revenue?
# Horizontal Bar Chart is appropriate for this type of question because it is the most easy to analyze when representing revenue numbers for each category.

category_col = "category" if "category" in df.columns else "region"
q4_df = (
    df.groupby(category_col, as_index=False)["revenue"]
    .sum()
    .sort_values(by="revenue", ascending=True)
)

fig, ax = plt.subplots()
ax.barh(q4_df[category_col], q4_df["revenue"], color="#2b6cb0")
ax.set_title(f"Total Revenue by {category_col.title()}")
ax.set_xlabel("Total Revenue ($)")
ax.set_ylabel(category_col.title())
ax.ticklabel_format(style="plain", axis="x")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=300)
plt.close(fig)

print("Custom Graph done with business question.")

print("--- Exercise 5 ---")
fig, ax = plt.subplots()
sns.barplot(data=q1_df, x="region", y="revenue", color="#2b6cb0", ax=ax)
ax.set_title("Total Revenue by Region (Seaborn)")
ax.set_xlabel("Region")
ax.set_ylabel("Total Revenue ($)")
ax.ticklabel_format(style="plain", axis="y")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=300)
plt.close(fig)

print("Exercise 1 graph replaced with seaborn.")
# Seaborn requires less code to produce a graph with the data given. Preferrable and simpler to write.

print("--- Exercise 6 ---")
order_id_col = "order_id" if "order_id" in df.columns else "revenue"

q6_df = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=(order_id_col, "count"),
)
q6_df["avg_order_value"] = q6_df["total_revenue"] / q6_df["order_count"]
print("\nQ6 Regional Summary:")
print(q6_df)

# The region with the most orders is South and the region with the highest average order value is North.