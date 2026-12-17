
import os
import pandas as pd
import fitz

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")

files = {
    "Ember": os.path.join(RAW_DIR, "ember", "ember_yearly_electricity.csv"),
    "OWID Electricity Mix": os.path.join(RAW_DIR, "owid", "owid_electricity_mix.csv"),
    "OWID Generation": os.path.join(RAW_DIR, "owid", "owid_generation_by_source.csv"),
    "Energy Institute Excel": os.path.join(
        RAW_DIR, "energy_institute", "energy_institute_data.xlsx"
    )
}

OUTPUT_DIR = os.path.join(BASE_DIR, "docs", "source_audit")
os.makedirs(OUTPUT_DIR, exist_ok=True)

report = []

def inspect_dataframe(name, df):
    print("\n" + "=" * 65)
    print("SOURCE:", name)
    print("=" * 65)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head().to_string(index=False))

    print("\nMissing values:")
    print(df.isnull().sum().to_string())

    print("\nData types:")
    print(df.dtypes.to_string())

    report.append(f"\nSOURCE: {name}")
    report.append(f"Shape: {df.shape}")
    report.append(f"Columns: {df.columns.tolist()}")

for name, path in files.items():
    if not os.path.exists(path):
        print("\nFILE NOT FOUND:", path)
        continue

    try:
        if path.endswith(".csv"):
            df = pd.read_csv(path)
            inspect_dataframe(name, df)

        elif path.endswith(".xlsx"):
            excel = pd.ExcelFile(path)

            print("\nENERGY INSTITUTE SHEETS:")
            print(excel.sheet_names)

            for sheet in excel.sheet_names:
                df = pd.read_excel(path, sheet_name=sheet)
                inspect_dataframe(name + " - " + sheet, df)

    except Exception as e:
        print("ERROR:", name, e)

# Inspect Energy Institute PDF
pdf_path = os.path.join(
    RAW_DIR, "energy_institute", "energy_institute_report.pdf"
)

if os.path.exists(pdf_path):
    print("\n" + "=" * 65)
    print("ENERGY INSTITUTE PDF")
    print("=" * 65)

    pdf = fitz.open(pdf_path)
    print("Total pages:", len(pdf))

    for page_no in [0, 1, 2, 10, 20, 30]:
        if page_no < len(pdf):
            print(f"\nPAGE {page_no + 1}")
            print(pdf[page_no].get_text()[:1200])

with open(
    os.path.join(OUTPUT_DIR, "source_inspection.txt"),
    "w",
    encoding="utf-8"
) as f:
    f.write("\n".join(report))

print("\nINSPECTION COMPLETED!")
print("Report saved in docs/source_audit/source_inspection.txt")
