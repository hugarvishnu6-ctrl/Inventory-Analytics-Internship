import pandas as pd
import numpy as np
import os

print("=" * 65)
print("             INVENTORY ANALYTICS - DAY 3")
print("                 KPI CALCULATIONS")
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

print("\nCLEANED DATASETS LOADED SUCCESSFULLY!")

print("Inventory Shape:", inventory_df.shape)
print("Sales Shape:", sales_df.shape)

print("\n" + "=" * 65)
print("STEP 3: INVENTORY KPIs")
print("=" * 65)

total_products = inventory_df["Product_ID"].nunique()

total_stock = inventory_df["Stock_Quantity"].sum()

inventory_value = (
    inventory_df["Stock_Quantity"] *
    inventory_df["Unit_Cost_INR"]
).sum()

potential_sales_value = (
    inventory_df["Stock_Quantity"] *
    inventory_df["Selling_Price_INR"]
).sum()

out_of_stock = (
    inventory_df["Stock_Quantity"] == 0
).sum()

reorder_products = (
    (inventory_df["Stock_Quantity"] > 0) &
    (inventory_df["Stock_Quantity"] <= inventory_df["Reorder_Level"])
).sum()

adequate_stock = (
    inventory_df["Stock_Quantity"] > inventory_df["Reorder_Level"]
).sum()

print("Total Products:", total_products)
print("Total Stock Units:", total_stock)
print("Inventory Value (INR):", round(inventory_value, 2))
print("Potential Sales Value (INR):", round(potential_sales_value, 2))
print("Out of Stock Products:", out_of_stock)
print("Products Requiring Reorder:", reorder_products)
print("Products With Adequate Stock:", adequate_stock)

print("\n" + "=" * 65)
print("STEP 4: SALES KPIs")
print("=" * 65)

total_transactions = sales_df["Transaction_ID"].nunique()

total_units_sold = sales_df["Quantity_Sold"].sum()

total_revenue = sales_df["Revenue_INR"].sum()

total_cost = sales_df["Cost_of_Goods_INR"].sum()

total_profit = sales_df["Profit_INR"].sum()

if total_revenue > 0:
    profit_margin = (total_profit / total_revenue) * 100
else:
    profit_margin = 0

if total_transactions > 0:
    average_order_value = total_revenue / total_transactions
else:
    average_order_value = 0

print("Total Transactions:", total_transactions)
print("Total Units Sold:", total_units_sold)
print("Total Revenue (INR):", round(total_revenue, 2))
print("Total Cost (INR):", round(total_cost, 2))
print("Total Profit (INR):", round(total_profit, 2))
print("Profit Margin (%):", round(profit_margin, 2))
print("Average Order Value (INR):", round(average_order_value, 2))

print("\n" + "=" * 65)
print("STEP 5: CATEGORY-WISE SALES ANALYSIS")
print("=" * 65)

category_analysis = (
    sales_df.groupby("Category")
    .agg(
        Total_Quantity_Sold=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Cost=("Cost_of_Goods_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
)

category_analysis["Profit_Margin_Percent"] = np.where(
    category_analysis["Total_Revenue"] > 0,
    category_analysis["Total_Profit"] /
    category_analysis["Total_Revenue"] * 100,
    0
)

category_analysis = category_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print(category_analysis)

print("\n" + "=" * 65)
print("STEP 6: CITY-WISE SALES ANALYSIS")
print("=" * 65)

city_analysis = (
    sales_df.groupby("City")
    .agg(
        Total_Transactions=("Transaction_ID", "nunique"),
        Total_Quantity_Sold=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
)

city_analysis = city_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print(city_analysis)

print("\n" + "=" * 65)
print("STEP 7: PRODUCT-WISE SALES ANALYSIS")
print("=" * 65)

product_analysis = (
    sales_df.groupby(
        ["Product_ID", "Product_Name", "Category"]
    )
    .agg(
        Total_Quantity_Sold=("Quantity_Sold", "sum"),
        Total_Revenue=("Revenue_INR", "sum"),
        Total_Profit=("Profit_INR", "sum")
    )
    .reset_index()
)

product_analysis = product_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nTOP 10 PRODUCTS BY REVENUE:")
print(product_analysis.head(10))

print("\n" + "=" * 65)
print("STEP 8: INVENTORY CATEGORY ANALYSIS")
print("=" * 65)

inventory_category_analysis = (
    inventory_df.groupby("Category")
    .agg(
        Total_Products=("Product_ID", "nunique"),
        Total_Stock=("Stock_Quantity", "sum"),
        Inventory_Value=(
            "Stock_Quantity",
            lambda x: 0
        )
    )
    .reset_index()
)

inventory_df["Inventory_Value"] = (
    inventory_df["Stock_Quantity"] *
    inventory_df["Unit_Cost_INR"]
)

inventory_category_analysis = (
    inventory_df.groupby("Category")
    .agg(
        Total_Products=("Product_ID", "nunique"),
        Total_Stock=("Stock_Quantity", "sum"),
        Inventory_Value=("Inventory_Value", "sum")
    )
    .reset_index()
)

print(inventory_category_analysis)

print("\n" + "=" * 65)
print("STEP 9: TOP PERFORMERS")
print("=" * 65)

top_product = product_analysis.iloc[0]

top_category = category_analysis.iloc[0]

top_city = city_analysis.iloc[0]

print(
    "Highest Revenue Product:",
    top_product["Product_Name"]
)
print(
    "Highest Revenue Category:",
    top_category["Category"]
)
print(
    "Highest Revenue City:",
    top_city["City"]
)
kpi_summary = pd.DataFrame({

    "KPI": [
        "Total Products",
        "Total Stock Units",
        "Inventory Value (INR)",
        "Potential Sales Value (INR)",
        "Out of Stock Products",
        "Products Requiring Reorder",
        "Adequate Stock Products",
        "Total Transactions",
        "Total Units Sold",
        "Total Revenue (INR)",
        "Total Cost (INR)",
        "Total Profit (INR)",
        "Profit Margin (%)",
        "Average Order Value (INR)"
    ],

    "Value": [
        total_products,
        total_stock,
        round(inventory_value, 2),
        round(potential_sales_value, 2),
        out_of_stock,
        reorder_products,
        adequate_stock,
        total_transactions,
        total_units_sold,
        round(total_revenue, 2),
        round(total_cost, 2),
        round(total_profit, 2),
        round(profit_margin, 2),
        round(average_order_value, 2)
    ]
})
os.makedirs("Reports", exist_ok=True)
output_path = "Reports/Day3_Inventory_KPI_Report.xlsx"
with pd.ExcelWriter(
    output_path,
    engine="openpyxl"
) as writer:
    kpi_summary.to_excel(
        writer,
        sheet_name="KPI_Summary",
        index=False
    )
    category_analysis.to_excel(
        writer,
        sheet_name="Category_Analysis",
        index=False
    )
    city_analysis.to_excel(
        writer,
        sheet_name="City_Analysis",
        index=False
    )
    product_analysis.to_excel(
        writer,
        sheet_name="Product_Analysis",
        index=False
    )
    inventory_category_analysis.to_excel(
        writer,
        sheet_name="Inventory_Category",
        index=False
    )
print("\nKPI REPORT EXPORTED SUCCESSFULLY!")
print("\n" + "=" * 65)
print("             DAY 3 FINAL KPI SUMMARY")
print("=" * 65)
print("Total Products:", total_products)
print("Total Stock:", total_stock)
print("Inventory Value:", round(inventory_value, 2))
print("Out of Stock:", out_of_stock)
print("Reorder Products:", reorder_products)
print("Total Revenue:", round(total_revenue, 2))
print("Total Profit:", round(total_profit, 2))
print("Profit Margin:", round(profit_margin, 2), "%")
print("Average Order Value:", round(average_order_value, 2))
print("\nTop Product:", top_product["Product_Name"])
print("Top Category:", top_category["Category"])
print("Top City:", top_city["City"])
print("\nReport Location:", output_path)
print("\n" + "=" * 65)
print("       DAY 3 KPI CALCULATIONS COMPLETED!")
print("=" * 65)