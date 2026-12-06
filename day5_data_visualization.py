import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 65)
print("             INVENTORY ANALYTICS - DAY 5")
print("              DATA VISUALIZATION & CHARTS")
print("=" * 65)

os.makedirs("Reports", exist_ok=True)

print("\nReports folder created successfully!")

file_path = "Cleaned_Data/Inventory_Analytics_Cleaned.xlsx"

inventory_df = pd.read_excel(
    file_path,
    sheet_name="Cleaned_Inventory"
)

sales_df = pd.read_excel(
    file_path,
    sheet_name="Cleaned_Sales"
)

sales_df["Date"] = pd.to_datetime(sales_df["Date"])

print("\nCLEANED DATASETS LOADED SUCCESSFULLY!")

print("Inventory Shape:", inventory_df.shape)
print("Sales Shape:", sales_df.shape)

inventory_df["Inventory_Value"] = (
    inventory_df["Stock_Quantity"] *
    inventory_df["Unit_Cost_INR"]
)

sales_df["Month"] = sales_df["Date"].dt.to_period("M").astype(str)

print("\nDATA PREPARATION COMPLETED!")

print("\nCHART 1: INVENTORY STATUS PIE CHART")

inventory_status = inventory_df["Inventory_Status"].value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    inventory_status,
    labels=inventory_status.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Inventory Status Distribution")

plt.tight_layout()

plt.savefig("Reports/Day5_01_Inventory_Status.png")

plt.show()

print("\nCHART 2: CATEGORY-WISE STOCK")

category_stock = (
    inventory_df.groupby("Category")["Stock_Quantity"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=category_stock,
    x="Category",
    y="Stock_Quantity"
)

plt.title("Category-Wise Stock Distribution")
plt.xlabel("Product Category")
plt.ylabel("Total Stock Quantity")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("Reports/Day5_02_Category_Stock.png")

plt.show()

print("\nCHART 3: CATEGORY-WISE REVENUE")

category_revenue = (
    sales_df.groupby("Category")["Revenue_INR"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=category_revenue,
    x="Category",
    y="Revenue_INR"
)

plt.title("Category-Wise Revenue Analysis")
plt.xlabel("Category")
plt.ylabel("Revenue (INR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("Reports/Day5_03_Category_Revenue.png")

plt.show()

print("\nCHART 4: MONTHLY REVENUE TREND")

monthly_revenue = (
    sales_df.groupby("Month")["Revenue_INR"]
    .sum()
    .reset_index()
)

plt.figure(figsize=(11, 6))

sns.lineplot(
    data=monthly_revenue,
    x="Month",
    y="Revenue_INR",
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.savefig("Reports/Day5_04_Monthly_Revenue.png")

plt.show()

print("\nCHART 5: CITY-WISE SALES")

city_revenue = (
    sales_df.groupby("City")["Revenue_INR"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=city_revenue,
    x="City",
    y="Revenue_INR"
)

plt.title("City-Wise Revenue Analysis")
plt.xlabel("City")
plt.ylabel("Revenue (INR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("Reports/Day5_05_City_Revenue.png")

plt.show()

print("\nCHART 6: TOP 10 PRODUCTS")

top_products = (
    sales_df.groupby("Product_Name")["Revenue_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

plt.figure(figsize=(11, 7))

sns.barplot(
    data=top_products,
    x="Revenue_INR",
    y="Product_Name"
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (INR)")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("Reports/Day5_06_Top_Products.png")

plt.show()

print("\nCHART 7: CATEGORY-WISE PROFIT")

category_profit = (
    sales_df.groupby("Category")["Profit_INR"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=category_profit,
    x="Category",
    y="Profit_INR"
)

plt.title("Category-Wise Profit Analysis")
plt.xlabel("Category")
plt.ylabel("Profit (INR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("Reports/Day5_07_Category_Profit.png")

plt.show()

print("\nCHART 8: STOCK VS REORDER LEVEL")

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=inventory_df,
    x="Reorder_Level",
    y="Stock_Quantity",
    hue="Inventory_Status",
    s=80
)

plt.title("Stock Quantity vs Reorder Level")
plt.xlabel("Reorder Level")
plt.ylabel("Stock Quantity")

plt.tight_layout()

plt.savefig("Reports/Day5_08_Stock_vs_Reorder.png")

plt.show()

print("\nCHART 9: SALES QUANTITY DISTRIBUTION")

plt.figure(figsize=(10, 6))

sns.histplot(
    data=sales_df,
    x="Quantity_Sold",
    bins=15,
    kde=True
)

plt.title("Sales Quantity Distribution")
plt.xlabel("Quantity Sold")
plt.ylabel("Number of Transactions")

plt.tight_layout()

plt.savefig("Reports/Day5_09_Sales_Distribution.png")

plt.show()

print("\nCHART 10: REVENUE VS PROFIT")

comparison_data = (
    sales_df.groupby("Category")
    .agg(
        Revenue=("Revenue_INR", "sum"),
        Profit=("Profit_INR", "sum")
    )
    .reset_index()
)

comparison_melted = comparison_data.melt(
    id_vars="Category",
    value_vars=["Revenue", "Profit"],
    var_name="Metric",
    value_name="Amount"
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=comparison_melted,
    x="Category",
    y="Amount",
    hue="Metric"
)

plt.title("Revenue vs Profit by Category")
plt.xlabel("Category")
plt.ylabel("Amount (INR)")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("Reports/Day5_10_Revenue_Profit.png")

plt.show()

output_path = "Reports/Day5_Visualization_Report.xlsx"

with pd.ExcelWriter(
    output_path,
    engine="openpyxl"
) as writer:

    inventory_status.to_frame(
        name="Product_Count"
    ).to_excel(
        writer,
        sheet_name="Inventory_Status"
    )

    category_stock.to_excel(
        writer,
        sheet_name="Category_Stock",
        index=False
    )

    category_revenue.to_excel(
        writer,
        sheet_name="Category_Revenue",
        index=False
    )

    monthly_revenue.to_excel(
        writer,
        sheet_name="Monthly_Revenue",
        index=False
    )

    city_revenue.to_excel(
        writer,
        sheet_name="City_Revenue",
        index=False
    )

    top_products.to_excel(
        writer,
        sheet_name="Top_Products",
        index=False
    )

    category_profit.to_excel(
        writer,
        sheet_name="Category_Profit",
        index=False
    )

    comparison_data.to_excel(
        writer,
        sheet_name="Revenue_Profit",
        index=False
    )

print("\nVISUALIZATION REPORT EXPORTED SUCCESSFULLY!")

print("\n" + "=" * 65)
print("                 DAY 5 FINAL SUMMARY")
print("=" * 65)

print("Total Inventory Products:", len(inventory_df))

print("Total Sales Transactions:", len(sales_df))

print("Total Charts Created: 10")

print("Chart Folder: Reports/")

print("Excel Report:", output_path)

print("\n" + "=" * 65)
print("       DAY 5 DATA VISUALIZATION COMPLETED!")
print("=" * 65)