"""
Price Analysis Script
---------------------
Compares selling price with Market Mean Reference (MMR) values.
"""

import pandas as pd

df = pd.read_csv("data/raw/vehicle_sales_cleaned.csv")

# Compute average sale price and MMR by make
avg_price_by_make = (
    df.groupby('make')
      .agg(avg_sale_price=('sellingprice', 'mean'),
           avg_mmr=('mmr', 'mean'),
           count=('sellingprice', 'count'))
      .reset_index()
      .sort_values('count', ascending=False)
)

# Export results
avg_price_by_make.to_csv("outputs/csv/avg_price_by_make.csv", index=False)
print("✅ Exported: outputs/csv/avg_price_by_make.csv")