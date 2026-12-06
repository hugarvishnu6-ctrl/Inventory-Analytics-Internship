import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 65)
print("             INVENTORY ANALYTICS - DAY 4")
print("          EXPLORATORY DATA ANALYSIS (EDA)")
print("=" * 65)

file_path = "Cleaned_Data/Inventory_Analytics_Cleaned.xlsx"

inventory_df = pd.read_excel(
    file_path,
    sheet_name="Cleaned_Inventory"
)

sales_df = pd.read_excel(
    file_path,
    sheet_name="Cleaned_Sales"
)
inventory_df["Last_Restock_Date"] = pd.to_datetime(
    inventory_df["Last_Restock_Date"]
)
sales_df["Date"] = pd.to_datetime(
    sales_df["Date"]
)
print("\nCLEANED DATASETS LOADED SUCCESSFULLY!")
print("Inventory Shape:", inventory_df.shape)
print("Sales Shape:", sales_df.shape)
print("\n" + "=" * 65)
print("STEP 3: BASIC DATA ANALYSIS")
print("=" * 65)
print("\nInventory Statistical Summary:")
print(inventory_df.describe())
print("\nSales Statistical Summary:")
print(sales_df.describe())
print("\n" + "=" * 65)
print("STEP 4: INVENTORY STATUS ANALYSIS")
print("=" * 65)
inventory_status = inventory_df["Inventory_Status"].value_counts()
print(inventory_status)
plt.figure(figsize=(8, 5))
inventory_status.plot(
    kind="bar",
    title="Inventory Status Distribution"
)
plt.xlabel("Inventory Status")
plt.ylabel("Number of Products")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("Reports/Day4_Inventory_Status.png")
plt.show()
print("\n" + "=" * 65)
print("STEP 5: CATEGORY-WISE INVENTORY ANALYSIS")
print("=" * 65)
category_inventory = (
    inventory_df.groupby("Category")
    .agg(
        Total_Products=("Product_ID", "nunique"),
        Total_Stock=("Stock_Quantity", "sum")
    )
    .reset_index()
)
print(category_inventory)
plt.figure(figsize=(10, 5))
sns.barplot(
    data=category_inventory,
    x="Category",
    y="Total_Stock"
)
plt.title("Category-Wise Stock Distribution")
plt.xlabel("Product Category")
plt.ylabel("Total Stock")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Reports/Day4_Category_Stock.png")
plt.show()
print("\n" + "=" * 65)
print("STEP 6: CATEGORY-WISE SALES ANALYSIS")
print("=" * 65)
category_sales = (
    sales_df.groupby("Category")
    .agg(
        Total_Quantity=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

print(category_sales)

plt.figure(figsize=(10, 5))

sns.barplot(
    data=category_sales,
    x="Category",
    y="Total_Revenue"
)

plt.title("Category-Wise Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue (INR)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Reports/Day4_Category_Revenue.png")
plt.show()

print("\n" + "=" * 65)
print("STEP 7: CITY-WISE SALES ANALYSIS")
print("=" * 65)

city_sales = (
    sales_df.groupby("City")
    .agg(
        Total_Quantity=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

print(city_sales)

plt.figure(figsize=(10, 5))

sns.barplot(
    data=city_sales,
    x="City",
    y="Total_Revenue"
)

plt.title("City-Wise Revenue Analysis")
plt.xlabel("City")
plt.ylabel("Revenue (INR)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Reports/Day4_City_Revenue.png")
plt.show()

print("\n" + "=" * 65)
print("STEP 8: MONTHLY REVENUE ANALYSIS")
print("=" * 65)

sales_df["Month"] = sales_df["Date"].dt.to_period("M").astype(str)

monthly_sales = (
    sales_df.groupby("Month")
    .agg(
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
)

print(monthly_sales)

plt.figure(figsize=(10, 5))

sns.lineplot(
    data=monthly_sales,
    x="Month",
    y="Total_Revenue",
    marker="o"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("Reports/Day4_Monthly_Revenue.png")
plt.show()

print("\n" + "=" * 65)
print("STEP 9: TOP 10 PRODUCTS ANALYSIS")
print("=" * 65)

top_products = (
    sales_df.groupby("Product_Name")
    .agg(
        Total_Quantity=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
    .head(10)
)

print(top_products)

plt.figure(figsize=(11, 6))

sns.barplot(
    data=top_products,
    x="Total_Revenue",
    y="Product_Name"
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (INR)")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("Reports/Day4_Top_Products.png")
plt.show()

print("\n" + "=" * 65)
print("STEP 10: PROFIT ANALYSIS")
print("=" * 65)

profit_analysis = (
    sales_df.groupby("Category")["Profit_INR"]
    .sum()
    .sort_values(ascending=False)
)

print(profit_analysis)

plt.figure(figsize=(9, 5))

profit_analysis.plot(
    kind="bar",
    title="Category-Wise Profit Analysis"
)

plt.xlabel("Category")
plt.ylabel("Profit (INR)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("Reports/Day4_Category_Profit.png")
plt.show()

print("\n" + "=" * 65)
print("STEP 11: STOCK VS REORDER LEVEL")
print("=" * 65)

inventory_df["Stock_Difference"] = (
    inventory_df["Stock_Quantity"] -
    inventory_df["Reorder_Level"]
)

print(
    inventory_df[
        [
            "Product_Name",
            "Stock_Quantity",
            "Reorder_Level",
            "Stock_Difference"
        ]
    ].head(10)
)

plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=inventory_df,
    x="Reorder_Level",
    y="Stock_Quantity",
    hue="Inventory_Status"
)
plt.title("Stock Quantity vs Reorder Level")
plt.xlabel("Reorder Level")
plt.ylabel("Stock Quantity")
plt.tight_layout()
plt.savefig("Reports/Day4_Stock_vs_Reorder.png")
plt.show()

print("\n" + "=" * 65)
print("STEP 12: CORRELATION ANALYSIS")
print("=" * 65)

correlation_data = sales_df[
    [
        "Quantity_Sold",
        "Unit_Selling_Price_INR",
        "Revenue_INR",
        "Unit_Cost_INR",
        "Cost_of_Goods_INR",
        "Profit_INR"
    ]
]
correlation_matrix = correlation_data.corr()
print(correlation_matrix)
plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Sales Data Correlation Heatmap")
plt.tight_layout()
plt.savefig("Reports/Day4_Correlation_Heatmap.png")
plt.show()
print("\n" + "=" * 65)
print("STEP 13: BUSINESS INSIGHTS")
print("=" * 65)
top_category = category_sales.iloc[0]

top_city = city_sales.iloc[0]

top_product = top_products.iloc[0]

low_stock_products = inventory_df[
    inventory_df["Stock_Quantity"] <=
    inventory_df["Reorder_Level"]
]

out_of_stock_products = inventory_df[
    inventory_df["Stock_Quantity"] == 0
]

print(
    "Highest Revenue Category:",
    top_category["Category"]
)

print(
    "Highest Revenue City:",
    top_city["City"]
)

print(
    "Highest Revenue Product:",
    top_product["Product_Name"]
)

print(
    "Products At or Below Reorder Level:",
    len(low_stock_products)
)

print(
    "Out of Stock Products:",
    len(out_of_stock_products)
)

os.makedirs("Reports", exist_ok=True)

output_path = "Reports/Day4_EDA_Report.xlsx"

with pd.ExcelWriter(
    output_path,
    engine="openpyxl"
) as writer:

    category_inventory.to_excel(
        writer,
        sheet_name="Category_Inventory",
        index=False
    )

    category_sales.to_excel(
        writer,
        sheet_name="Category_Sales",
        index=False
    )

    city_sales.to_excel(
        writer,
        sheet_name="City_Sales",
        index=False
    )

    monthly_sales.to_excel(
        writer,
        sheet_name="Monthly_Revenue",
        index=False
    )
    top_products.to_excel(
        writer,
        sheet_name="Top_Products",
        index=False
    )
    profit_analysis.to_frame(
        name="Total_Profit"
    ).to_excel(
        writer,
        sheet_name="Profit_Analysis"
    )
    correlation_matrix.to_excel(
        writer,
        sheet_name="Correlation"
    )
print("\nEDA REPORT EXPORTED SUCCESSFULLY!")
print("\n" + "=" * 65)
print("                 DAY 4 FINAL SUMMARY")
print("=" * 65)
print("Total Products:", len(inventory_df))
print("Total Sales Transactions:", len(sales_df))
print("Highest Revenue Category:", top_category["Category"])
print("Highest Revenue City:", top_city["City"])
print("Highest Revenue Product:", top_product["Product_Name"])
print("Products Requiring Stock Attention:", len(low_stock_products))
print("Out of Stock Products:", len(out_of_stock_products))
print("\nEDA Report Location:", output_path)
print("\n" + "=" * 65)
print("       DAY 4 EXPLORATORY DATA ANALYSIS COMPLETED!")
print("=" * 65)

