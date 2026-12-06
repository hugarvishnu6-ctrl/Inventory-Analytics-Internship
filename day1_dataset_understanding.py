import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("=" * 60)
print("INVENTORY ANALYTICS - DAY 1")
print("BUSINESS & DATASET UNDERSTANDING")
print("=" * 60)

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

print("\n--- INVENTORY DATA: FIRST 5 ROWS ---")
print(inventory_df.head())

print("\n--- SALES DATA: FIRST 5 ROWS ---")
print(sales_df.head())

print("\n--- DATASET SHAPE ---")

print("Inventory Dataset:", inventory_df.shape)
print("Sales Dataset:", sales_df.shape)

print("\n--- INVENTORY COLUMNS ---")
print(inventory_df.columns.tolist())

print("\n--- SALES COLUMNS ---")
print(sales_df.columns.tolist())

print("\n--- INVENTORY DATA TYPES ---")
print(inventory_df.dtypes)

print("\n--- SALES DATA TYPES ---")
print(sales_df.dtypes)

print("\n--- INVENTORY MISSING VALUES ---")
print(inventory_df.isnull().sum())

print("\n--- SALES MISSING VALUES ---")
print(sales_df.isnull().sum())

print("\n--- INVENTORY STATISTICAL SUMMARY ---")
print(inventory_df.describe())

print("\n--- SALES STATISTICAL SUMMARY ---")
print(sales_df.describe())

print("\n--- DUPLICATE RECORDS ---")

inventory_duplicates = inventory_df.duplicated().sum()
sales_duplicates = sales_df.duplicated().sum()

print("Inventory Duplicates:", inventory_duplicates)
print("Sales Duplicates:", sales_duplicates)

print("\n--- PRODUCT CATEGORY ANALYSIS ---")

category_analysis = inventory_df["Category"].value_counts()

print(category_analysis)

print("\n--- INVENTORY STATUS ANALYSIS ---")

status_analysis = inventory_df["Inventory_Status"].value_counts()

print(status_analysis)

print("\n--- UNIQUE RECORD ANALYSIS ---")

print(
    "Total Unique Products:",
    inventory_df["Product_ID"].nunique()
)

print(
    "Total Unique Sales Transactions:",
    sales_df["Transaction_ID"].nunique()
)

os.makedirs("Documentation", exist_ok=True)
output_path = "Documentation/Day1_Analysis_Report.xlsx"

with pd.ExcelWriter(output_path, engine="openpyxl") as writer:

    inventory_df.head(5).to_excel(
        writer,
        sheet_name="Inventory_Preview",
        index=False
    )

    sales_df.head(5).to_excel(
        writer,
        sheet_name="Sales_Preview",
        index=False
    )

    inventory_info = pd.DataFrame({
        "Column Name": inventory_df.columns,
        "Data Type": inventory_df.dtypes.astype(str).values,
        "Missing Values": inventory_df.isnull().sum().values
    })

    inventory_info.to_excel(
        writer,
        sheet_name="Inventory_Info",
        index=False
    )

    sales_info = pd.DataFrame({
        "Column Name": sales_df.columns,
        "Data Type": sales_df.dtypes.astype(str).values,
        "Missing Values": sales_df.isnull().sum().values
    })

    sales_info.to_excel(
        writer,
        sheet_name="Sales_Info",
        index=False
    )

    inventory_df.describe().to_excel(
        writer,
        sheet_name="Inventory_Statistics"
    )

    sales_df.describe().to_excel(
        writer,
        sheet_name="Sales_Statistics"
    )

    duplicate_report = pd.DataFrame({
        "Dataset": ["Inventory", "Sales"],
        "Duplicate Records": [
            inventory_duplicates,
            sales_duplicates
        ]
    })

    duplicate_report.to_excel(
        writer,
        sheet_name="Duplicate_Analysis",
        index=False
    )

    category_analysis.to_frame(
        name="Product Count"
    ).to_excel(
        writer,
        sheet_name="Category_Analysis"
    )

    status_analysis.to_frame(
        name="Product Count"
    ).to_excel(
        writer,
        sheet_name="Inventory_Status"
    )

print("\nDAY 1 ANALYSIS REPORT SAVED SUCCESSFULLY!")
print("Report Location:", output_path)
print("\n" + "=" * 60)
print("DAY 1 PROJECT SUMMARY")
print("=" * 60)

print("Total Products:", len(inventory_df))
print("Total Sales Transactions:", len(sales_df))

print(
    "Total Missing Values in Inventory:",
    inventory_df.isnull().sum().sum()
)

print(
    "Total Missing Values in Sales:",
    sales_df.isnull().sum().sum()
)

print("Inventory Duplicate Records:", inventory_duplicates)
print("Sales Duplicate Records:", sales_duplicates)

print("\nInventory Status:")
print(status_analysis)

print("\n" + "=" * 60)
print("DAY 1 ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 60)