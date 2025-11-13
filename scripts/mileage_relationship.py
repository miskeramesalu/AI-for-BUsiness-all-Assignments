"""
Mileage Relationship Script
---------------------------
Analyzes the correlation between odometer readings and selling price.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/vehicle_sales_cleaned.csv")

mileage_df = df[['odometer', 'sellingprice']].dropna()
corr = mileage_df['odometer'].corr(mileage_df['sellingprice'])
slope, intercept = np.polyfit(mileage_df['odometer'], mileage_df['sellingprice'], 1)

print(f"📈 Correlation: {corr:.4f}")
print(f"Equation: sellingprice ≈ {slope:.6f} * odometer + {intercept:.2f}")

plt.figure(figsize=(8,5))
plt.scatter(mileage_df['odometer'], mileage_df['sellingprice'], alpha=0.5)
x = np.linspace(mileage_df['odometer'].min(), mileage_df['odometer'].max(), 100)
plt.plot(x, slope*x + intercept, color='red')
plt.title("Odometer vs Selling Price (Linear Fit)")
plt.xlabel("Odometer")
plt.ylabel("Selling Price")
plt.tight_layout()
plt.savefig("outputs/charts/odometer_vs_price.png")
plt.show()

print("✅ Chart saved: outputs/charts/odometer_vs_price.png")