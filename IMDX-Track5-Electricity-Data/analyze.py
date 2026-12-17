import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("data/processed/ember_cleaned.csv")

df["Year"] = pd.to_numeric(df["Year"])
df["Generation (TWh)"] = pd.to_numeric(df["Generation (TWh)"], errors="coerce")

Path("reports/figures").mkdir(parents=True, exist_ok=True)

# 1. Total generation by electricity source
source = df.groupby("Electricity source")["Generation (TWh)"].sum().sort_values(ascending=False)
source.to_csv("reports/source_summary.csv")
source.plot(kind="bar", title="Total Electricity Generation by Source (2010–2024)")
plt.ylabel("Generation (TWh)")
plt.tight_layout()
plt.savefig("reports/figures/source_comparison.png")
plt.close()

# 2. Year-wise generation trend
year_source = df.groupby(["Year", "Electricity source"])["Generation (TWh)"].sum().unstack()
year_source.to_csv("reports/yearly_source_summary.csv")
year_source.plot(figsize=(11, 6), marker="o")
plt.title("Electricity Generation Trends (2010–2024)")
plt.xlabel("Year")
plt.ylabel("Generation (TWh)")
plt.tight_layout()
plt.savefig("reports/figures/yearly_trends.png")
plt.close()

# 3. Top 10 countries by generation
country = df.groupby("Area")["Generation (TWh)"].sum().nlargest(10)
country.to_csv("reports/country_summary.csv")
country.sort_values().plot(kind="barh", title="Top 10 Countries by Electricity Generation")
plt.xlabel("Generation (TWh)")
plt.tight_layout()
plt.savefig("reports/figures/top_countries.png")
plt.close()

print("Analysis completed successfully.")
print("Charts saved in reports/figures/")
print("Summary CSV files saved in reports/")
