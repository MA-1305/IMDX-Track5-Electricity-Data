
import pandas as pd

file_path = "data/raw/energy_institute/energy_institute_data.xlsx"

# Load selected countries
selected = pd.read_csv("docs/country_selection.csv")

# Load Energy Institute data
raw = pd.read_excel(
    file_path,
    sheet_name="Electricity Generation - TWh",
    header=None,
    engine="openpyxl"
)

# Country names in the workbook
ei_countries = (
    raw.iloc[:, 0]
    .dropna()
    .astype(str)
    .str.strip()
    .unique()
)

# Load coverage report
coverage = pd.read_csv(
    "data/processed/ei_total_generation_coverage.csv"
)

print("\nCOUNTRIES WITH MISSING DATA")
print("=" * 50)

missing = coverage[coverage["available_years"] == 0]

for _, row in missing.iterrows():

    country = row["country"]

    print("\nMissing country:", country)

    matches = [
        name for name in ei_countries
        if country.lower() in name.lower()
        or name.lower() in country.lower()
    ]

    print("Possible workbook matches:", matches)

print("\nALL SELECTED COUNTRIES")
print(coverage.to_string(index=False))
