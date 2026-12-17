
import os
import pandas as pd

folder = "data/raw/energy_institute"

print("ENERGY INSTITUTE FILES")
print("=" * 50)

for filename in os.listdir(folder):

    path = os.path.join(folder, filename)

    if os.path.isfile(path):

        print("\nFile:", filename)
        print("Size:", os.path.getsize(path), "bytes")

        if filename.lower().endswith(".xlsx"):

            try:
                excel = pd.ExcelFile(path, engine="openpyxl")

                print("Sheets:", excel.sheet_names)

                for sheet in excel.sheet_names:
                    df = pd.read_excel(
                        path,
                        sheet_name=sheet,
                        engine="openpyxl",
                        header=None,
                        nrows=10
                    )

                    print("\nSheet:", sheet)
                    print(df.to_string(index=False, header=False))

            except Exception as e:
                print("Cannot read as Excel:", e)
