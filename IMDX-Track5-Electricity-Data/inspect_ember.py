
import pandas as pd

file_path = "data/raw/ember/ember_yearly_electricity.csv"

df = pd.read_csv(file_path)

print("=" * 60)
print("EMBER DATASET INSPECTION")
print("=" * 60)

print("\nDataset shape:", df.shape)

print("\nAvailable columns:")
print(df.columns.tolist())

print("\nUnique Area Types:")
print(df["Area type"].dropna().unique())

print("\nElectricity Sources:")
print(df["Electricity source"].dropna().unique())

print("\nYears available:")
print(df["Year"].min(), "to", df["Year"].max())

print("\nSample country records:")
print(
    df[["Area", "ISO 3 code", "Year",
        "Electricity source", "Generation (TWh)"]]
    .head(15).to_string(index=False)
)

print("\nCountry coverage:")

countries = pd.read_csv("docs/country_selection.csv")

for _, row in countries.iterrows():

    iso = row["iso3"]

    country_data = df[df["ISO 3 code"] == iso]

    print(
        row["country"],
        "| Records:", len(country_data),
        "| First year:",
        country_data["Year"].min(),
        "| Last year:",
        country_data["Year"].max()
    )
