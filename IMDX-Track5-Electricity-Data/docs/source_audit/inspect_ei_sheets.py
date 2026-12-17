
import pandas as pd

file_path = "data/raw/energy_institute/energy_institute_data.xlsx"

sheets = [
    "Electricity Generation - TWh",
    "Renewables Generation by Source",
    "Elec generation by fuel",
    "Definitions"
]

for sheet in sheets:

    print("\n" + "=" * 80)
    print("SHEET:", sheet)
    print("=" * 80)

    df = pd.read_excel(
        file_path,
        sheet_name=sheet,
        header=None,
        nrows=15
    )

    print("\nFIRST 15 ROWS (RAW EXCEL):\n")
    print(df.to_string(index=False, header=False))

print("\nHEADER INSPECTION COMPLETED!")
