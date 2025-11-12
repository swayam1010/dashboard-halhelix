import pandas as pd
import json
import openpyxl

# Load the Excel file
excel_file = 'Dashboards.xlsx'
wb = openpyxl.load_workbook(excel_file)

# Read the sheet with all data
df = pd.read_excel(excel_file, sheet_name='Curriculum ', header=None)

# Display first 30 rows to understand structure
print("First 30 rows of the Excel file:")
print(df.head(30).to_string())
print("\n" + "="*80 + "\n")

# Display last 20 rows
print("Last 20 rows of the Excel file:")
print(df.tail(20).to_string())
