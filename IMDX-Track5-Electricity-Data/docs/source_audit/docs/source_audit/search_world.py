
import pandas as pd

file_path = "data/raw/energy_institute/energy_institute_data.xlsx"

df = pd.read_excel(
    file_path,
    sheet_name="Electricity Generation - TWh",
    header=None
)

world_rows = df[
    df.astype(str).apply(
        lambda col: col.str.contains(
            "Total World",
            case=False,
            na=False
        )
    ).any(axis=1)
]

print("\nWORLD ELECTRICITY GENERATION:")
print(world_rows.to_string(index=True, header=False))

print("\nWORLD ROW INSPECTION COMPLETED!")
