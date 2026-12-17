
import pandas as pd
from pathlib import Path

base_path = Path("data/raw")

# Find all downloaded datasets
files = {
    "OWID": list((base_path / "owid").glob("*.csv")),
    "Energy Institute": list((base_path / "energy_institute").glob("*.xlsx")),
    "Ember": list((base_path / "ember").glob("*.csv"))
}

for source, file_list in files.items():

    print("\n" + "=" * 60)
    print(source)
    print("=" * 60)

    if not file_list:
        print("File not found! Check the folder.")
        continue

    file_path = file_list[0]
    print("File:", file_path.name)

    try:
        if file_path.suffix == ".csv":

            df = pd.read_csv(file_path, nrows=5)

            print("Columns:")
            print(df.columns.tolist())

            print("\nFirst 5 rows:")
            print(df.to_string(index=False))

        elif file_path.suffix == ".xlsx":

            excel = pd.ExcelFile(file_path)

            print("Available sheets:")
            print(excel.sheet_names)

            for sheet in excel.sheet_names:
                print("\nSheet:", sheet)

                df = pd.read_excel(
                    file_path,
                    sheet_name=sheet,
                    nrows=5
                )

                print("Columns:")
                print(df.columns.tolist())

                print("\nFirst 5 rows:")
                print(df.to_string(index=False))

    except Exception as e:
        print("Error:", e)
