import pandas as pd

df = pd.read_csv("retail_sales_dataset.csv")

print("Shape (rows, columns):", df.shape)
print("\n--- Column Info & Data Types ---")
print(df.info())
print("\n--- Missing Values Per Column ---")
print(df.isnull().sum())
print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())
print("\n--- First 5 Rows ---")
print(df.head())