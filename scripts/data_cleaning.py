"""
Data Cleaning Script
--------------------
Cleans and prepares the vehicle dataset for analysis.
"""

import pandas as pd

# Load data
df = pd.read_csv("data/Vehicle_Sales_Dataset - Vehicle_Sales_Dataset.csv")

# Normalize columns
df.columns = [c.strip().lower() for c in df.columns]

# Convert numeric columns
for col in ['sellingprice', 'mmr', 'odometer', 'year', 'condition']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Remove rows with missing key fields
df = df.dropna(subset=['make', 'model', 'sellingprice'])

# Save cleaned version
df.to_csv("data/raw/vehicle_sales_cleaned.csv", index=False)
print("✅ Cleaned dataset saved to data/raw/vehicle_sales_cleaned.csv")