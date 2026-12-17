
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv(
    "data/processed/ember_total_generation_2010_2024.csv"
)

# Create output folder
os.makedirs("outputs/eda", exist_ok=True)

print("\n========== DATASET OVERVIEW ==========")

print("\nDataset Shape:", df.shape)

print("\nFirst 10 Records:")
print(df.head(10))

print("\nStatistical Summary:")
print(df["total_generation_twh"].describe())

# 1. Total electricity generation by country
country_generation = (
    df.groupby("country")["total_generation_twh"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== COUNTRY-WISE GENERATION ==========")
print(country_generation)

plt.figure(figsize=(12, 7))
country_generation.plot(kind="bar")
plt.title("Total Electricity Generation by Country (2010-2024)")
plt.xlabel("Country")
plt.ylabel("Generation (TWh)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/eda/country_generation.png")
plt.show()

# 2. Year-wise global generation
year_generation = (
    df.groupby("year")["total_generation_twh"]
    .sum()
)

plt.figure(figsize=(10, 5))
year_generation.plot(kind="line", marker="o")
plt.title("Electricity Generation Trend (2010-2024)")
plt.xlabel("Year")
plt.ylabel("Generation (TWh)")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/eda/yearly_generation.png")
plt.show()

# 3. Country-wise generation heatmap
pivot = df.pivot(
    index="country",
    columns="year",
    values="total_generation_twh"
)

plt.figure(figsize=(15, 9))
sns.heatmap(pivot, cmap="YlGnBu")
plt.title("Country-wise Electricity Generation Heatmap")
plt.tight_layout()
plt.savefig("outputs/eda/generation_heatmap.png")
plt.show()

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Charts saved inside outputs/eda/")
