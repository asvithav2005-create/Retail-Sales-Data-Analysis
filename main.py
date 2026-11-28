import pandas as pd
import matplotlib.pyplot as plt

# Load Excel dataset
df = pd.read_excel("retail_shop_sales_10000_rows.xlsx")

# Dataset information
print(df.head())
print("Dataset Shape:", df.shape)
print("Columns:", df.columns.tolist())
df.info()

print("Duplicate Rows:", df.duplicated().sum())
print("Missing Values:", df.isnull().sum().sum())

# Basic summary
print("Total Sales:", df["Sales_Amount"].sum())
print("Total Profit:", df["Profit"].sum())
print("Total Quantity Sold:", df["Quantity"].sum())
print("Average Sales:", round(df["Sales_Amount"].mean(), 2))

# Category-wise sales summary
category_sales = df.groupby("Category")["Sales_Amount"].sum()
print("\nCategory-wise Sales:")
print(category_sales.map(lambda x: f"{x:,.2f}").to_string())

# Prepare chart data
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_sales = df.groupby(df["Order_Date"].dt.to_period("M"))["Sales_Amount"].sum()

payment_sales = df.groupby("Payment_Method")["Sales_Amount"].sum()
channel_sales = df.groupby("Sales_Channel")["Sales_Amount"].sum()

# Create 4 charts in one window
fig, axes = plt.subplots(2, 2, figsize=(16, 10))

# Chart 1: Category-wise Sales
axes[0, 0].bar(category_sales.index, category_sales.values, color="royalblue")
axes[0, 0].set_title("Category-wise Sales")
axes[0, 0].set_xlabel("Category")
axes[0, 0].set_ylabel("Total Sales")
axes[0, 0].tick_params(axis="x", rotation=45)

# Chart 2: Monthly Sales Trend
axes[0, 1].plot(
    monthly_sales.index.astype(str), monthly_sales.values, marker="o", color="green"
)
axes[0, 1].set_title("Monthly Sales Trend")
axes[0, 1].set_xlabel("Month")
axes[0, 1].set_ylabel("Total Sales")
axes[0, 1].tick_params(axis="x", rotation=45)

# Chart 3: Payment Method-wise Sales
axes[1, 0].bar(payment_sales.index, payment_sales.values, color="purple")
axes[1, 0].set_title("Payment Method-wise Sales")
axes[1, 0].set_xlabel("Payment Method")
axes[1, 0].set_ylabel("Total Sales")
axes[1, 0].tick_params(axis="x", rotation=45)

# Chart 4: Sales Channel-wise Sales
axes[1, 1].bar(channel_sales.index, channel_sales.values, color="darkorange")
axes[1, 1].set_title("Sales Channel-wise Sales")
axes[1, 1].set_xlabel("Sales Channel")
axes[1, 1].set_ylabel("Total Sales")
axes[1, 1].tick_params(axis="x", rotation=45)

# Layout and save dashboard image
fig.tight_layout()
fig.savefig("retail_sales_dashboard.png", dpi=300, bbox_inches="tight")

plt.show()

# Final project summary
print("\n===== RETAIL SALES PROJECT SUMMARY =====")
print("Total Sales:", round(df["Sales_Amount"].sum(), 2))
print("Total Profit:", round(df["Profit"].sum(), 2))
print("Total Quantity Sold:", df["Quantity"].sum())
print("Top Sales Category:", df.groupby("Category")["Sales_Amount"].sum().idxmax())
print("Top Profit Category:", df.groupby("Category")["Profit"].sum().idxmax())
print("Total Orders:", df["Order_ID"].nunique())
print("Total Customers:", df["Customer_ID"].nunique())
