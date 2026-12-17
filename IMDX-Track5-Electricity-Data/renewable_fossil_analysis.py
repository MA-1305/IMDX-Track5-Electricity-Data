
import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. LOAD ORIGINAL EMBER DATASET
# ==========================================

input_file = "data/raw/ember/ember_yearly_electricity.csv"

df = pd.read_csv(input_file)

print("Original dataset loaded:", df.shape)

# ==========================================
# 2. SELECT COUNTRIES AND YEARS
# ==========================================

countries = [
    "Argentina", "Australia", "Bangladesh", "Brazil",
    "Canada", "China", "Ethiopia", "France",
    "Germany", "India", "Indonesia", "Japan",
    "Kenya", "Nepal", "Nigeria", "Pakistan",
    "South Africa", "United Kingdom",
    "United States", "Vietnam"
]

# Ember uses "Viet Nam" in its original dataset
df["country"] = df["Area"].replace({"Viet Nam": "Vietnam"})

df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
df["Generation (TWh)"] = pd.to_numeric(
    df["Generation (TWh)"], errors="coerce"
)

df = df[
    (df["country"].isin(countries)) &
    (df["Year"].between(2010, 2024))
].copy()

# ==========================================
# 3. SELECT INDIVIDUAL ENERGY SOURCES
# ==========================================

renewable_sources = [
    "Solar",
    "Wind",
    "Hydro",
    "Bioenergy",
    "Other renewables"
]

fossil_sources = [
    "Coal",
    "Gas",
    "Other fossil"
]

all_sources = renewable_sources + fossil_sources

# Exclude aggregated source records
df = df[
    df["Is aggregated source"].astype(str).str.lower().isin(
        ["false", "0", "no"]
    )
]

# Keep only individual renewable and fossil sources
df = df[df["Electricity source"].isin(all_sources)]

# ==========================================
# 4. CALCULATE GENERATION
# ==========================================

energy = df.pivot_table(
    index=["country", "Year"],
    columns="Electricity source",
    values="Generation (TWh)",
    aggfunc="sum",
    fill_value=0
)

energy = energy.reindex(columns=all_sources, fill_value=0)

energy["renewable_twh"] = energy[renewable_sources].sum(axis=1)

energy["fossil_twh"] = energy[fossil_sources].sum(axis=1)

energy = energy.reset_index()

# ==========================================
# 5. LOAD TOTAL GENERATION
# ==========================================

total = pd.read_csv(
    "data/processed/ember_total_generation_2010_2024.csv"
)

total["country"] = total["country"].replace(
    {"Viet Nam": "Vietnam"}
)

total = total.rename(columns={
    "year": "Year",
    "total_generation_twh": "total_generation_twh"
})

result = energy.merge(
    total[["country", "Year", "total_generation_twh"]],
    on=["country", "Year"],
    how="left"
)

result["renewable_share_pct"] = (
    result["renewable_twh"] /
    result["total_generation_twh"] * 100
)

result["fossil_share_pct"] = (
    result["fossil_twh"] /
    result["total_generation_twh"] * 100
)

# ==========================================
# 6. COUNTRY-WISE SUMMARY
# ==========================================

summary = result.groupby("country", as_index=False).agg(
    renewable_twh=("renewable_twh", "sum"),
    fossil_twh=("fossil_twh", "sum"),
    total_generation_twh=("total_generation_twh", "sum")
)

summary["renewable_share_pct"] = (
    summary["renewable_twh"] /
    summary["total_generation_twh"] * 100
)

summary["fossil_share_pct"] = (
    summary["fossil_twh"] /
    summary["total_generation_twh"] * 100
)

summary = summary.sort_values(
    "renewable_share_pct", ascending=False
)

# ==========================================
# 7. YEAR-WISE SUMMARY
# ==========================================

yearly = result.groupby("Year", as_index=False).agg(
    renewable_twh=("renewable_twh", "sum"),
    fossil_twh=("fossil_twh", "sum"),
    total_generation_twh=("total_generation_twh", "sum")
)

yearly["renewable_share_pct"] = (
    yearly["renewable_twh"] /
    yearly["total_generation_twh"] * 100
)

# ==========================================
# 8. CREATE OUTPUT FOLDER
# ==========================================

os.makedirs("outputs/renewable_fossil", exist_ok=True)

# Save CSV reports
result.to_csv(
    "outputs/renewable_fossil/country_year_analysis.csv",
    index=False
)

summary.to_csv(
    "outputs/renewable_fossil/country_summary.csv",
    index=False
)

yearly.to_csv(
    "outputs/renewable_fossil/yearly_summary.csv",
    index=False
)

# ==========================================
# 9. PRINT RESULTS
# ==========================================

print("\n========== COUNTRY-WISE ENERGY ANALYSIS ==========")
print(summary.to_string(index=False))

print("\n========== YEAR-WISE ENERGY ANALYSIS ==========")
print(yearly.to_string(index=False))

print("\nCountries found:", summary["country"].nunique())

print("\nTotal country-year records:", len(result))

# ==========================================
# 10. VISUALIZATION 1
# RENEWABLE VS FOSSIL BY COUNTRY
# ==========================================

plt.figure(figsize=(14, 7))

summary.set_index("country")[
    ["renewable_twh", "fossil_twh"]
].plot(kind="bar", figsize=(14, 7))

plt.title("Renewable vs Fossil Generation by Country (2010-2024)")
plt.xlabel("Country")
plt.ylabel("Generation (TWh)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/renewable_fossil/country_comparison.png"
)
plt.show()

# ==========================================
# 11. VISUALIZATION 2
# YEARLY GENERATION COMPARISON
# ==========================================

plt.figure(figsize=(11, 6))

plt.stackplot(
    yearly["Year"],
    yearly["renewable_twh"],
    yearly["fossil_twh"],
    labels=["Renewable", "Fossil"],
    alpha=0.8
)

plt.title("Renewable vs Fossil Generation Trend (2010-2024)")
plt.xlabel("Year")
plt.ylabel("Generation (TWh)")
plt.legend(loc="upper left")
plt.tight_layout()

plt.savefig(
    "outputs/renewable_fossil/yearly_comparison.png"
)
plt.show()

# ==========================================
# 12. VISUALIZATION 3
# RENEWABLE SHARE BY COUNTRY
# ==========================================

plt.figure(figsize=(14, 7))

plt.bar(
    summary["country"],
    summary["renewable_share_pct"]
)

plt.title("Renewable Electricity Share by Country (2010-2024)")
plt.xlabel("Country")
plt.ylabel("Renewable Share (%)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    "outputs/renewable_fossil/renewable_share.png"
)
plt.show()

# ==========================================
# 13. VISUALIZATION 4
# YEARLY RENEWABLE SHARE
# ==========================================

plt.figure(figsize=(10, 6))

plt.plot(
    yearly["Year"],
    yearly["renewable_share_pct"],
    marker="o"
)

plt.title("Renewable Energy Share Trend (2010-2024)")
plt.xlabel("Year")
plt.ylabel("Renewable Share (%)")
plt.grid(True)
plt.tight_layout()

plt.savefig(
    "outputs/renewable_fossil/renewable_trend.png"
)
plt.show()

print("\n========================================")
print("RENEWABLE VS FOSSIL ANALYSIS COMPLETED!")
print("========================================")
print("All CSV reports and charts saved in:")
print("outputs/renewable_fossil/")
