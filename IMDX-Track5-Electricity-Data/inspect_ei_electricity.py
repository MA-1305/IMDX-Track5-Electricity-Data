
import pandas as pd

file_path = "data/raw/energy_institute/energy_institute_data.xlsx"

sheets_to_check = [
    "Electricity Generation - TWh",
    "Elec generation by fuel",
    "Renewables Generation by Source"
]

output_file = "ei_electricity_details.txt"

with open(output_file, "w", encoding="utf-8") as output:

    for sheet in sheets_to_check:

        output.write("\n" + "=" * 70 + "\n")
        output.write("SHEET: " + sheet + "\n")
        output.write("=" * 70 + "\n")

        df = pd.read_excel(
            file_path,
            sheet_name=sheet,
            header=None,
            nrows=12,
            engine="openpyxl"
        )

        output.write("\nFirst 12 rows:\n")
        output.write(df.to_string(index=False, header=False))

        output.write("\n\nShape of inspected data: ")
        output.write(str(df.shape))
        output.write("\n")

print("Inspection completed successfully!")
print("Output saved to:", output_file)
