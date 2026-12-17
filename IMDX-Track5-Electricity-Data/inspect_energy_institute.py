
import pandas as pd

file_path = "data/raw/energy_institute/energy_institute_data.xlsx"

# Read Excel workbook
excel = pd.ExcelFile(file_path, engine="openpyxl")

print("ENERGY INSTITUTE WORKBOOK")
print("=" * 60)

print("\nAvailable Sheets:")
print(excel.sheet_names)

# Inspect each sheet
for sheet in excel.sheet_names:

    print("\n" + "=" * 60)
    print("SHEET:", sheet)
    print("=" * 60)

    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        engine="openpyxl",
        nrows=5
    )

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.to_string(index=False))
