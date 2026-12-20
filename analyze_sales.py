
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project folder and file paths
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "campus_store_sales.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
PROFILE_FILE = OUTPUT_DIR / "data_profile.txt"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load dataset
df = pd.read_csv(DATA_FILE)

# Convert sale_date into a proper date format
df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

# Calculate order revenue
df["order_revenue"] = df["quantity"] * df["unit_price"]

# Data profiling
total_rows = len(df)
missing_values = df.isnull().sum()
duplicate_orders = df["order_id"].duplicated().sum()
unique_orders = df["order_id"].nunique()

start_date = df["sale_date"].min()
end_date = df["sale_date"].max()
date_count = df["sale_date"].nunique()

invalid_quantity = (df["quantity"] <= 0).sum()
invalid_price = (df["unit_price"] <= 0).sum()

# Identify the highest-quantity transaction
unusual_order = df.loc[df["quantity"].idxmax()]

# Create profile report
report = []

report.append("=" * 60)
report.append("CAMPUS STORE - DATA PROFILE")
report.append("=" * 60)

report.append("\n1. DATASET OVERVIEW")
report.append(f"Total transactions: {total_rows}")
report.append(f"Unique order IDs: {unique_orders}")
report.append(f"Number of categories: {df['category'].nunique()}")
report.append(f"Regions covered: {', '.join(sorted(df['region'].dropna().unique()))}")
report.append(f"Dates covered: {date_count}")
report.append(f"Date range: {start_date.date()} to {end_date.date()}")

report.append("\n2. COLUMN DATA TYPES")
report.append(df.dtypes.to_string())

report.append("\n3. MISSING VALUE CHECK")
report.append(missing_values.to_string())

report.append("\n4. DATA QUALITY CHECKS")
report.append(f"Duplicate order IDs: {duplicate_orders}")
report.append(f"Invalid quantities (<= 0): {invalid_quantity}")
report.append(f"Invalid unit prices (<= 0): {invalid_price}")
report.append(f"Missing or invalid dates: {df['sale_date'].isna().sum()}")

report.append("\n5. UNUSUAL OBSERVATION")
report.append(
    f"Order ID: {unusual_order['order_id']}\n"
    f"Quantity: {unusual_order['quantity']}\n"
    f"Unit price: Rs. {unusual_order['unit_price']}\n"
    f"Order revenue: Rs. {unusual_order['order_revenue']}"
)
report.append(
    "Assessment: This is a relatively high-quantity transaction. "
    "It is treated as valid because the quantity and price are positive "
    "and there is no evidence that the transaction is incorrect."
)

report.append("\n6. PROFILING CONCLUSION")
report.append(
    "The dataset is suitable for exploratory sales analysis, subject to "
    "the checks above. This is synthetic data and may not represent "
    "actual campus store purchasing behaviour."
)

# Save profile report
PROFILE_FILE.write_text("\n".join(report), encoding="utf-8")

print("\n".join(report))
print(f"\nProfile saved to: {PROFILE_FILE}")

# ============================================================
# STAGE 3: REGIONAL SALES SUMMARIES
# ============================================================

# Calculate overall sales metrics
overall_revenue = df["order_revenue"].sum()
overall_orders = df["order_id"].nunique()

# Group sales by region
regional_summary = (
    df.groupby("region")
    .agg(
        order_count=("order_id", "nunique"),
        total_revenue=("order_revenue", "sum"),
        average_order_value=("order_revenue", "mean"),
        median_order_value=("order_revenue", "median")
    )
    .reset_index()
)

# Calculate total of regional values
regional_revenue_total = regional_summary["total_revenue"].sum()
regional_order_total = regional_summary["order_count"].sum()

# Verify reconciliation
revenue_match = regional_revenue_total == overall_revenue
orders_match = regional_order_total == overall_orders

# Save regional summary
SUMMARY_FILE = OUTPUT_DIR / "regional_summary.csv"
regional_summary.to_csv(SUMMARY_FILE, index=False)

# Display results
print("\n" + "=" * 60)
print("STAGE 3: REGIONAL SALES SUMMARY")
print("=" * 60)

print("\nREGIONAL PERFORMANCE")
print(regional_summary.to_string(index=False, float_format="%.2f"))

print("\nOVERALL SALES")
print(f"Total unique orders: {overall_orders}")
print(f"Overall revenue: Rs. {overall_revenue:,.2f}")

print("\nRECONCILIATION CHECK")
print(f"Regional revenue total: Rs. {regional_revenue_total:,.2f}")
print(f"Revenue reconciliation: {'PASS' if revenue_match else 'FAIL'}")
print(f"Regional order count: {regional_order_total}")
print(f"Order count reconciliation: {'PASS' if orders_match else 'FAIL'}")

# Stop execution if reconciliation fails
assert revenue_match, "Regional revenue does not match overall revenue!"
assert orders_match, "Regional order count does not match overall order count!"

print(f"\nRegional summary saved to: {SUMMARY_FILE}")

# ============================================================
# STAGE 4: CREATE FOUR SALES CHARTS
# ============================================================

CHART_DIR = BASE_DIR / "charts"
CHART_DIR.mkdir(exist_ok=True)

# 1. CATEGORY REVENUE
category_summary = (
    df.groupby("category")["order_revenue"]
    .sum()
    .sort_values(ascending=False)
)

category_summary.to_csv(
    OUTPUT_DIR / "category_revenue.csv",
    header=["total_revenue"]
)

plt.figure(figsize=(9, 5))
category_summary.plot(kind="bar")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=20, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(CHART_DIR / "category_revenue.png", dpi=300)
plt.close()


# 2. DAILY REVENUE
daily_summary = (
    df.groupby("sale_date")["order_revenue"]
    .sum()
    .sort_index()
)

daily_summary.to_csv(
    OUTPUT_DIR / "daily_revenue.csv",
    header=["total_revenue"]
)

plt.figure(figsize=(10, 5))
plt.plot(
    daily_summary.index,
    daily_summary.values,
    marker="o",
    linewidth=2
)
plt.title("Daily Sales Revenue")
plt.xlabel("Sale Date")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(CHART_DIR / "daily_revenue.png", dpi=300)
plt.close()


# 3. ORDER REVENUE DISTRIBUTION
plt.figure(figsize=(9, 5))
plt.hist(
    df["order_revenue"],
    bins=8,
    edgecolor="black"
)
plt.title("Distribution of Individual Order Revenue")
plt.xlabel("Order Revenue (Rs.)")
plt.ylabel("Number of Orders")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(CHART_DIR / "order_revenue_distribution.png", dpi=300)
plt.close()


# 4. REGIONAL ORDER VALUE COMPARISON
plt.figure(figsize=(8, 5))

df.boxplot(
    column="order_revenue",
    by="region",
    grid=False
)

plt.title("Comparison of Order Values by Region")
plt.suptitle("")
plt.xlabel("Region")
plt.ylabel("Order Revenue (Rs.)")
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig(CHART_DIR / "regional_order_values.png", dpi=300)
plt.close()


# CHART DATA VALIDATION
category_revenue_total = category_summary.sum()
daily_revenue_total = daily_summary.sum()

category_match = category_revenue_total == overall_revenue
daily_match = daily_revenue_total == overall_revenue

print("\n" + "=" * 60)
print("STAGE 4: CHART GENERATION AND VALIDATION")
print("=" * 60)

print("\nCATEGORY REVENUE")
print(category_summary.to_string())

print("\nDAILY REVENUE")
print(daily_summary.to_string())

print("\nCHART VALIDATION")
print(f"Category revenue total: Rs. {category_revenue_total:,.2f}")
print(f"Daily revenue total: Rs. {daily_revenue_total:,.2f}")
print(f"Category reconciliation: {'PASS' if category_match else 'FAIL'}")
print(f"Daily reconciliation: {'PASS' if daily_match else 'FAIL'}")

assert category_match, "Category revenue does not match overall revenue!"
assert daily_match, "Daily revenue does not match overall revenue!"

print("\nFour charts generated successfully:")
print("1. category_revenue.png")
print("2. daily_revenue.png")
print("3. order_revenue_distribution.png")
print("4. regional_order_values.png")

print(f"\nCharts saved in: {CHART_DIR}")

