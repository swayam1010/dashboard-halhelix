import pandas as pd
import json
import openpyxl

# Load the Excel file
excel_file = 'Dashboards.xlsx'
wb = openpyxl.load_workbook(excel_file)

print("Sheet names:", wb.sheetnames)
print("\n" + "="*50 + "\n")

# Analyze each sheet
for sheet_name in wb.sheetnames:
    print(f"Sheet: {sheet_name}")
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
    print(f"Shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst few rows:")
    print(df.head())
    print("\nData types:")
    print(df.dtypes)
    print("\n" + "="*50 + "\n")

# Save data to JSON format
all_data = {}
for sheet_name in wb.sheetnames:
    df = pd.read_excel(excel_file, sheet_name=sheet_name)
    # Convert NaN to None for JSON serialization
    df = df.where(pd.notna(df), None)
    all_data[sheet_name] = df.to_dict(orient='records')

with open('data.json', 'w') as f:
    json.dump(all_data, f, indent=2, default=str)

print("Data saved to data.json")
