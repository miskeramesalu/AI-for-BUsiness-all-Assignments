"""
Export Reports Script
---------------------
Generates summary CSV and Excel reports for MMR comparison.
"""

import pandas as pd
import os

df = pd.read_csv(os.path.join("data", "raw", "vehicle_sales_cleaned.csv"))

# Calculate MMR difference
df['mmr_pct_diff'] = (df['sellingprice'] - df['mmr']) / df['mmr']
valid = df[df['mmr'].notnull() & (df['mmr'] > 0)]

# Filter vehicles ±20% MMR
over_20 = valid[valid['mmr_pct_diff'] >= 0.20]
under_20 = valid[valid['mmr_pct_diff'] <= -0.20]

# Export CSV files
over_20.to_csv(os.path.join("outputs", "csv", "sold_over_20pct_above_MMR.csv"), index=False)
under_20.to_csv(os.path.join("outputs", "csv", "sold_over_20pct_below_MMR.csv"), index=False)

# Export Excel summary
excel_path = os.path.join("outputs", "excel", "vehicle_analysis_summary.xlsx")
with pd.ExcelWriter(excel_path) as writer:
    over_20.to_excel(writer, sheet_name="Above_MMR", index=False)
    under_20.to_excel(writer, sheet_name="Below_MMR", index=False)

print("✅ Reports generated:")
print(" - sold_over_20pct_above_MMR.csv")
print(" - sold_over_20pct_below_MMR.csv")
print(f" - Excel summary: {excel_path}")