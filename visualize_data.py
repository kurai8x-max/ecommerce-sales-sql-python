import os
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create images directory for README charts
os.makedirs("images", exist_ok=True)
sns.set_theme(style="whitegrid")

conn = sqlite3.connect("sales.db")

# --- Chart 1: Revenue vs Profit by Category ---
df_cat = pd.read_sql_query("""
    SELECT 
        product_category,
        ROUND(SUM(sales_amount) / 100000.0, 2) AS revenue_lakhs,
        ROUND(SUM(profit) / 100000.0, 2) AS profit_lakhs
    FROM sales
    WHERE order_status != 'Cancelled'
    GROUP BY product_category
    ORDER BY revenue_lakhs DESC;
""", conn)

fig, ax = plt.subplots(figsize=(10, 5))
x = range(len(df_cat))
width = 0.38
ax.bar([i - width/2 for i in x], df_cat["revenue_lakhs"], width, label="Revenue (₹ Lakhs)", color="#2b5c8f")
ax.bar([i + width/2 for i in x], df_cat["profit_lakhs"], width, label="Net Profit (₹ Lakhs)", color="#2ca02c")
ax.set_xticks(x)
ax.set_xticklabels(df_cat["product_category"], rotation=15)
ax.set_ylabel("Amount (₹ Lakhs)")
ax.set_title("Revenue vs. Net Profit by Product Category")
ax.legend()
plt.tight_layout()
plt.savefig("images/category_revenue_profit.png", dpi=300)
plt.close()

# --- Chart 2: Top 5 Cities by Net Profit ---
df_city = pd.read_sql_query("""
    SELECT 
        city,
        ROUND(SUM(profit) / 100000.0, 2) AS profit_lakhs
    FROM sales
    WHERE order_status != 'Cancelled'
    GROUP BY city
    ORDER BY profit_lakhs DESC
    LIMIT 5;
""", conn)

plt.figure(figsize=(8, 4.5))
sns.barplot(data=df_city, x="profit_lakhs", y="city", hue="city", palette="viridis", legend=False)
plt.xlabel("Net Profit (₹ Lakhs)")
plt.ylabel("City")
plt.title("Top 5 Cities by Net Profit")
plt.tight_layout()
plt.savefig("images/top_cities_profit.png", dpi=300)
plt.close()

# --- Chart 3: Return Rate by Payment Method ---
df_pay = pd.read_sql_query("""
    SELECT 
        payment_method,
        ROUND(SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) * 100.0 / COUNT(order_id), 2) AS return_rate_pct
    FROM sales
    GROUP BY payment_method
    ORDER BY return_rate_pct DESC;
""", conn)

plt.figure(figsize=(8, 4.5))
sns.barplot(data=df_pay, x="payment_method", y="return_rate_pct", hue="payment_method", palette="magma", legend=False)
plt.ylabel("Return Rate (%)")
plt.xlabel("Payment Method")
plt.title("Order Return Rate by Payment Method")
plt.ylim(0, 20)
plt.tight_layout()
plt.savefig("images/payment_return_rate.png", dpi=300)
plt.close()

conn.close()
print("Saved 3 charts successfully inside the 'images/' folder.")