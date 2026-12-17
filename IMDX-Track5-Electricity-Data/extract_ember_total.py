
import pandas as pd
import os

# Input file
input_file = "data/raw/ember/ember_yearly_electricity.csv"

# Output directory
output_dir = "data/processed"
os.makedirs(output_dir, exist_ok=True)

# Read dataset
df = pd.read_csv(input_file)

# Selected countries and ISO codes
countries = {
    "Argentina": "ARG",
    "Australia": "AUS",
    "Bangladesh": "BGD",
    "Brazil": "BRA",
    "Canada": "CAN",
    "China": "CHN",
    "Ethiopia": "ETH",
    "France": "FRA",
    "Germany": "DEU",
    "India": "IND",
    "Indonesia": "IDN",
    "Japan": "JPN",
    "Kenya": "KEN",
    "Nepal": "NPL",
    "Nigeria": "NGA",
    "Pakistan": "PAK",
    "South Africa": "ZAF",
    "United Kingdom": "GBR",
    "United States": "USA",
    "Vietnam": "VNM"
}

# Handle Vietnam naming difference
area_mapping = {
    "Vietnam": "Viet Nam"
}

# Filter total generation records
total = df[
    (df["Electricity source"] == "Total generation") &
    (df["Is aggregated source"] == True) &
    (df["Year"].between(2010, 2024))
].copy()

# Extract selected countries
results = []

for country, iso3 in countries.items():

    area_name = area_mapping.get(country, country)

    country_data = total[
        total["Area"] == area_name
    ][["Year", "Generation (TWh)"]].copy()

    country_data["country"] = country
    country_data["iso3"] = iso3

    country_data.rename(
        columns={"Generation (TWh)": "total_generation_twh"},
        inplace=True
    )

    results.append(country_data)

# Combine all countries
final_df = pd.concat(results, ignore_index=True)

# Arrange columns
final_df = final_df[
    ["country", "iso3", "Year", "total_generation_twh"]
]

final_df.rename(columns={"Year": "year"}, inplace=True)

# Sort data
final_df = final_df.sort_values(
    ["country", "year"]
).reset_index(drop=True)

# Validate data
print("\nDATA VALIDATION")
print("Total records:", len(final_df))
print("Unique countries:", final_df["country"].nunique())
print("Unique years:", final_df["year"].nunique())
print("Missing values:")
print(final_df.isnull().sum())

# Save CSV
output_file = os.path.join(
    output_dir,
    "ember_total_generation_2010_2024.csv"
)

final_df.to_csv(output_file, index=False)

# Country coverage report
coverage = final_df.groupby("country").agg(
    available_years=("year", "nunique"),
    first_year=("year", "min"),
    last_year=("year", "max")
).reset_index()

coverage["coverage_status"] = coverage[
    "available_years"
].apply(lambda x: "Complete" if x == 15 else "Incomplete")

coverage_file = os.path.join(
    output_dir,
    "ember_generation_coverage.csv"
)

coverage.to_csv(coverage_file, index=False)

print("\nCOUNTRY COVERAGE")
print(coverage.to_string(index=False))

print("\nEXTRACTION COMPLETED SUCCESSFULLY!")
print("Saved:", output_file)
print("Saved:", coverage_file)
