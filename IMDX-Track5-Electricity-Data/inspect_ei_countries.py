
import pandas as pd

file_path = "data/raw/energy_institute/energy_institute_data.xlsx"

missing_countries = ["Ethiopia", "Kenya", "Nepal", "Nigeria"]

excel = pd.ExcelFile(file_path, engine="openpyxl")

for sheet in excel.sheet_names:

    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=None,
        engine="openpyxl"
    )

    print("\nSHEET:", sheet)

    for country in missing_countries:

        found = []

        for row_index, row in df.iterrows():
            for col_index, value in row.items():

                if pd.notna(value):
                    if str(value).strip().lower() == country.lower():
                        found.append(
                            (row_index + 1, col_index + 1, value)
                        )

        print(country, ":", found)
