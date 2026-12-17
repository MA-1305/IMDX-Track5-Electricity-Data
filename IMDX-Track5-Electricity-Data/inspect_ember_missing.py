
import pandas as pd

file_path = "data/raw/ember/ember_yearly_electricity.csv"

df = pd.read_csv(file_path)

countries = [
    "Argentina", "Australia", "Bangladesh", "Brazil",
    "Canada", "China", "Ethiopia", "France",
    "Germany", "India", "Indonesia", "Japan",
    "Kenya", "Nepal", "Nigeria", "Pakistan",
    "South Africa", "United Kingdom", "United States",
    "Vietnam"
]

# Correct source filter
total = df[
    (df["Electricity source"] == "Total generation") &
    (df["Is aggregated source"] == True)
].copy()

# Check Vietnam naming
print("VIETNAM MATCHES:")
print(df[df["Area"].str.contains("viet", case=False, na=False)]["Area"].unique())

# Check country availability
print("\nCOUNTRY COVERAGE: 2010-2024")

for country in countries:

    if country == "Vietnam":
        possible_names = ["Vietnam", "Viet Nam"]
    else:
        possible_names = [country]

    country_data = total[
        total["Area"].isin(possible_names) &
        total["Year"].between(2010, 2024)
    ]

    years = sorted(country_data["Year"].unique())

    print(
        country,
        "| Records:", len(country_data),
        "| Years:", len(years),
        "| First:", min(years) if years else "NA",
        "| Last:", max(years) if years else "NA"
    )

print("\nINSPECTION COMPLETED")
