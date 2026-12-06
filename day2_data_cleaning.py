import pandas as pd
import numpy as np
import os

print("=" * 65)
print("             INVENTORY ANALYTICS - DAY 2")
print("              DATA CLEANING & PREPARATION")
print("=" * 65)

file_path = "Inventory_Analytics_Practice_Dataset.xlsx"

inventory_df = pd.read_excel(
    file_path,
    sheet_name="Inventory_Data"
)

sales_df = pd.read_excel(
    file_path,
    sheet_name="Sales_Data"
)

print("\nDATASETS LOADED SUCCESSFULLY!")

original_inventory_rows = len(inventory_df)
original_sales_rows = len(sales_df)

print("Original Inventory Shape:", inventory_df.shape)
print("Original Sales Shape:", sales_df.shape)

print("\n" + "=" * 65)
print("STEP 3: MISSING VALUE ANALYSIS")
print("=" * 65)

inventory_missing_before = inventory_df.isnull().sum()
sales_missing_before = sales_df.isnull().sum()

print("\nInventory Missing Values:")
print(inventory_missing_before)

print("\nSales Missing Values:")
print(sales_missing_before)

print("\n" + "=" * 65)
print("STEP 4: DUPLICATE ANALYSIS")
print("=" * 65)

inventory_duplicates = inventory_df.duplicated().sum()
sales_duplicates = sales_df.duplicated().sum()

print("Inventory Duplicates:", inventory_duplicates)
print("Sales Duplicates:", sales_duplicates)

inventory_df = inventory_df.drop_duplicates().copy()
sales_df = sales_df.drop_duplicates().copy()

print("\nDuplicate records removed successfully!")

print("\n" + "=" * 65)
print("STEP 6: DATA TYPE CORRECTION")
print("=" * 65)

inventory_df["Last_Restock_Date"] = pd.to_datetime(
    inventory_df["Last_Restock_Date"],
    errors="coerce"
)

sales_df["Date"] = pd.to_datetime(
    sales_df["Date"],
    errors="coerce"
)

print("Date columns converted successfully!")

print("\n" + "=" * 65)
print("STEP 7: TEXT STANDARDIZATION")
print("=" * 65)

inventory_text_columns = [
    "Product_ID",
    "Product_Name",
    "Category",
    "Supplier",
    "City",
    "Inventory_Status"
]

sales_text_columns = [
    "Transaction_ID",
    "Product_ID",
    "Product_Name",
    "Category",
    "City"
]

for column in inventory_text_columns:

    inventory_df[column] = (
        inventory_df[column]
        .astype("string")
        .str.strip()
    )

for column in sales_text_columns:

    sales_df[column] = (
        sales_df[column]
        .astype("string")
        .str.strip()
    )

print("Text columns standardized successfully!")

print("\n" + "=" * 65)
print("STEP 8: NUMERIC DATA TYPE VALIDATION")
print("=" * 65)

inventory_numeric_columns = [
    "Stock_Quantity",
    "Reorder_Level",
    "Unit_Cost_INR",
    "Selling_Price_INR",
    "Units_Sold_Last_30_Days"
]

sales_numeric_columns = [
    "Quantity_Sold",
    "Unit_Selling_Price_INR",
    "Revenue_INR",
    "Unit_Cost_INR",
    "Cost_of_Goods_INR",
    "Profit_INR"
]

for column in inventory_numeric_columns:

    inventory_df[column] = pd.to_numeric(
        inventory_df[column],
        errors="coerce"
    )

for column in sales_numeric_columns:

    sales_df[column] = pd.to_numeric(
        sales_df[column],
        errors="coerce"
    )

print("Numeric columns validated successfully!")

print("\n" + "=" * 65)
print("STEP 9: MISSING VALUE TREATMENT")
print("=" * 65)

for column in inventory_numeric_columns:

    if inventory_df[column].notna().any():

        inventory_df[column] = inventory_df[column].fillna(
            inventory_df[column].median()
        )

for column in sales_numeric_columns:

    if sales_df[column].notna().any():

        sales_df[column] = sales_df[column].fillna(
            sales_df[column].median()
        )

for column in inventory_text_columns:

    inventory_df[column] = inventory_df[column].fillna("Unknown")

for column in sales_text_columns:

    sales_df[column] = sales_df[column].fillna("Unknown")

print("Missing values handled where possible!")

print("\n" + "=" * 65)
print("STEP 10: INVALID VALUE ANALYSIS")
print("=" * 65)

invalid_inventory = (
    (inventory_df["Stock_Quantity"] < 0) |
    (inventory_df["Reorder_Level"] < 0) |
    (inventory_df["Unit_Cost_INR"] < 0) |
    (inventory_df["Selling_Price_INR"] < 0) |
    (inventory_df["Units_Sold_Last_30_Days"] < 0)
)

invalid_sales = (
    (sales_df["Quantity_Sold"] <= 0) |
    (sales_df["Unit_Selling_Price_INR"] < 0) |
    (sales_df["Unit_Cost_INR"] < 0) |
    (sales_df["Revenue_INR"] < 0) |
    (sales_df["Cost_of_Goods_INR"] < 0)
)

invalid_inventory_count = invalid_inventory.sum()
invalid_sales_count = invalid_sales.sum()

print("Invalid Inventory Records:", invalid_inventory_count)
print("Invalid Sales Records:", invalid_sales_count)

inventory_df = inventory_df[~invalid_inventory].copy()
sales_df = sales_df[~invalid_sales].copy()

print("\nInvalid records removed!")

print("\n" + "=" * 65)
print("STEP 12: DATA VALIDATION")
print("=" * 65)

inventory_df = inventory_df.dropna(
    subset=["Product_ID", "Last_Restock_Date"]
).copy()

sales_df = sales_df.dropna(
    subset=["Transaction_ID", "Product_ID", "Date"]
).copy()

print("Essential fields validated!")

print("\n" + "=" * 65)
print("STEP 13: IDENTIFIER VALIDATION")
print("=" * 65)

print(
    "Unique Inventory Product IDs:",
    inventory_df["Product_ID"].nunique()
)

print(
    "Unique Sales Transaction IDs:",
    sales_df["Transaction_ID"].nunique()
)

print("\n" + "=" * 65)
print("STEP 14: SALES CALCULATION VALIDATION")
print("=" * 65)

sales_df["Revenue_INR"] = (
    sales_df["Quantity_Sold"] *
    sales_df["Unit_Selling_Price_INR"]
)

sales_df["Cost_of_Goods_INR"] = (
    sales_df["Quantity_Sold"] *
    sales_df["Unit_Cost_INR"]
)

sales_df["Profit_INR"] = (
    sales_df["Revenue_INR"] -
    sales_df["Cost_of_Goods_INR"]
)

print("Revenue, cost and profit recalculated successfully!")

print("\n" + "=" * 65)
print("STEP 15: FINAL MISSING VALUE CHECK")
print("=" * 65)

print("\nInventory Missing Values:")
print(inventory_df.isnull().sum())

print("\nSales Missing Values:")
print(sales_df.isnull().sum())

print("\n" + "=" * 65)
print("STEP 16: FINAL DUPLICATE CHECK")
print("=" * 65)

print(
    "Inventory Duplicates:",
    inventory_df.duplicated().sum()
)

print(
    "Sales Duplicates:",
    sales_df.duplicated().sum()
)

os.makedirs("Cleaned_Data", exist_ok=True)
os.makedirs("Documentation", exist_ok=True)

cleaning_summary = pd.DataFrame({

    "Dataset": [
        "Inventory",
        "Sales"
    ],

    "Original Rows": [
        original_inventory_rows,
        original_sales_rows
    ],

    "Cleaned Rows": [
        len(inventory_df),
        len(sales_df)
    ],

    "Duplicates Initially": [
        inventory_duplicates,
        sales_duplicates
    ],

    "Invalid Rows Initially": [
        invalid_inventory_count,
        invalid_sales_count
    ],

    "Missing Values Remaining": [
        inventory_df.isnull().sum().sum(),
        sales_df.isnull().sum().sum()
    ],

    "Duplicates Remaining": [
        inventory_df.duplicated().sum(),
        sales_df.duplicated().sum()
    ]
})

output_path = (
    "Cleaned_Data/Inventory_Analytics_Cleaned.xlsx"
)

with pd.ExcelWriter(
    output_path,
    engine="openpyxl"
) as writer:

    inventory_df.to_excel(
        writer,
        sheet_name="Cleaned_Inventory",
        index=False
    )

    sales_df.to_excel(
        writer,
        sheet_name="Cleaned_Sales",
        index=False
    )

    cleaning_summary.to_excel(
        writer,
        sheet_name="Cleaning_Summary",
        index=False
    )

    inventory_df.isnull().sum().to_frame(
        name="Missing Values"
    ).to_excel(
        writer,
        sheet_name="Inventory_Missing"
    )

    sales_df.isnull().sum().to_frame(
        name="Missing Values"
    ).to_excel(
        writer,
        sheet_name="Sales_Missing"
    )

print("\nCLEANED DATASETS EXPORTED SUCCESSFULLY!")

print("\n" + "=" * 65)
print("              DAY 2 FINAL SUMMARY")
print("=" * 65)

print(
    "Original Inventory Records:",
    original_inventory_rows
)

print(
    "Cleaned Inventory Records:",
    len(inventory_df)
)

print(
    "Original Sales Records:",
    original_sales_rows
)

print(
    "Cleaned Sales Records:",
    len(sales_df)
)

print(
    "Total Inventory Missing Values:",
    inventory_df.isnull().sum().sum()
)

print(
    "Total Sales Missing Values:",
    sales_df.isnull().sum().sum()
)

print(
    "Inventory Duplicate Records:",
    inventory_df.duplicated().sum()
)

print(
    "Sales Duplicate Records:",
    sales_df.duplicated().sum()
)

print("\nCleaned Dataset Location:", output_path)

print("\n" + "=" * 65)
print("       DAY 2 DATA CLEANING COMPLETED!")
print("=" * 65)