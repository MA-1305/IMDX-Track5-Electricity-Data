
import pandas as pd

df = pd.read_csv("docs/country_selection.csv")

print("Total countries:", len(df))
print("Unique countries:", df["country"].nunique())
print("Unique ISO codes:", df["iso3"].nunique())

print("\nCountry List:")
print(df[["country", "iso3"]])

print("\nCountries to investigate:")
print(df[df["data_quality_watchlist"] == "Yes - investigate"]["country"])
