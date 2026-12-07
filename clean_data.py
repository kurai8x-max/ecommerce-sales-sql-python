import pandas as pd

# 1. Load raw dataset
df = pd.read_csv("retail_sales_dataset.csv")
raw_rows = len(df)

# 2. Drop completely blank rows & exact duplicates
df = df.dropna(how="all")
df = df.drop_duplicates()

# 3. Standardize text formatting (strip spaces & fix inconsistent capitalization)
text_cols = ["region", "city", "product_category", "product_name", "payment_method", "order_status", "gender"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.title()

# 4. Convert order_date to standard YYYY-MM-DD format
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
df = df.dropna(subset=["order_date"])

# 5. Handle missing numeric values logically
df["discount_pct"] = df["discount_pct"].fillna(0.0)
df["quantity"] = df["quantity"].fillna(df["quantity"].median()).astype(int)
df["age"] = df["age"].fillna(df["age"].median()).astype(int)
df["days_to_ship"] = df["days_to_ship"].fillna(df["days_to_ship"].median()).astype(int)
# Note: customer_satisfaction is left as NaN where customers did not leave a rating

# 6. Export cleaned dataset
output_file = "cleaned_retail_sales.csv"
df.to_csv(output_file, index=False)

print(f"Raw rows:     {raw_rows}")
print(f"Cleaned rows: {len(df)} (Removed {raw_rows - len(df)} blank/duplicate/invalid rows)")
print(f"Saved clean dataset to: {output_file}")
print("\n--- Remaining Nulls After Cleaning ---")
print(df.isnull().sum()[df.isnull().sum() > 0])