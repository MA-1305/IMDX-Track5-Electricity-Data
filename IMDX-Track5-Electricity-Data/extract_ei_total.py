
import pandas as pd
from pathlib import Path

# File paths
file_path = "data/raw/energy_institute/energy_institute_data.xlsx"
country_file = "docs/country_selection.csv"

output_folder = Path("data/processed")
output_folder.mkdir(parents=True, exist_ok=True)

# Read selected countries
countries = pd.read_csv(country_file)

# Read Energy Institute sheet without assuming headers
raw = pd.read_excel(
    file_path,
    sheet_name="Electricity Generation - TWh",
    header=None,
    engine="openpyxl"
)

# Extract years from the third row
year_row = raw.iloc[2]

year_columns = {}

for col in range(1, len(year_row)):
    value = year_row.iloc[col]

    try:
        year = int(float(value))

        if 2010 <= year <= 2024:
            year_columns[col] = year

    except (ValueError, TypeError):
        continue

# Country name variations
aliases = {
    "USA": ["US", "United States"],
    "GBR": ["UK", "United Kingdom"],
}

# Extract country records
records = []

for _, selected in countries.iterrows():

    country = selected["country"]
    iso3 = selected["iso3"]

    possible_names = [country] + aliases.get(iso3, [])

    matched_rows = raw[
        raw.iloc[:, 0].astype(str).str.strip().isin(possible_names)
    ]

    if matched_rows.empty:
        records.append({
            "country": country,
            "iso3": iso3,
            "year": None,
            "generation_twh": None,
            "status": "Country not found"
        })
        continue

    country_row = matched_rows.iloc[0]

    for col, year in year_columns.items():

        value = pd.to_numeric(
            pd.Series([country_row.iloc[col]]),
            errors="coerce"
        ).iloc[0]

        records.append({
            "country": country,
            "iso3": iso3,
            "year": year,
            "generation_twh": value,
            "status": "Available" if pd.notna(value) else "Missing value"
        })

# Create output DataFrame
result = pd.DataFrame(records)

# Save extracted data
result.to_csv(
    output_folder / "ei_total_generation_2010_2024.csv",
    index=False
)

# Create country coverage report
coverage = result.groupby(
    ["country", "iso3"]
).agg(
    available_years=("generation_twh", "count"),
    first_year=("year", "min"),
    last_year=("year", "max")
).reset_index()

coverage["expected_years"] = 15

coverage["coverage_status"] = coverage.apply(
    lambda row: (
        "Complete"
        if row["available_years"] == 15
        else "Incomplete"
    ),
    axis=1
)

coverage.to_csv(
    output_folder / "ei_total_generation_coverage.csv",
    index=False
)

print("\nEXTRACTION COMPLETED")
print("=" * 50)

print("Countries selected:", len(countries))
print("Years selected:", len(year_columns))
print("Records generated:", len(result))

print("\nCountry coverage:")
print(coverage.to_string(index=False))

print("\nFiles saved:")
print("1. data/processed/ei_total_generation_2010_2024.csv")
print("2. data/processed/ei_total_generation_coverage.csv")
