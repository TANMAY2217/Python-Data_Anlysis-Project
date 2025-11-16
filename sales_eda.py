
import pandas as pd

# Load data
df = pd.read_csv('../PowerBI-Projects/Sales-Customer-Insights/sales_data.csv')

print("Shape of data:", df.shape)
print("\nColumns:", df.columns.tolist())

print("\nPreview:")
print(df.head())

print("\nMissing values per column:")
print(df.isna().sum())

print("\nSummary statistics (numeric columns):")
print(df.describe())

print("\nSales by Region:")
print(df.groupby('Region')['SalesAmount'].sum().sort_values(ascending=False))

print("\nSales by Customer Segment:")
print(df.groupby('CustomerSegment')['SalesAmount'].sum().sort_values(ascending=False))
