import sqlite3
import pandas as pd

# 1. Load cleaned CSV into a local SQLite database
df = pd.read_csv("cleaned_retail_sales.csv")
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)

# 2. Define business queries
queries = {
    "1. Revenue & Profit by Product Category": """
        SELECT 
            product_category,
            COUNT(order_id) AS total_orders,
            ROUND(SUM(sales_amount), 2) AS total_revenue,
            ROUND(SUM(profit), 2) AS total_profit,
            ROUND(SUM(profit) * 100.0 / SUM(sales_amount), 2) AS profit_margin_pct
        FROM sales
        WHERE order_status != 'Cancelled'
        GROUP BY product_category
        ORDER BY total_revenue DESC;
    """,
    "2. Top 5 Cities by Net Profit": """
        SELECT 
            city,
            region,
            COUNT(order_id) AS orders,
            ROUND(SUM(profit), 2) AS net_profit
        FROM sales
        WHERE order_status != 'Cancelled'
        GROUP BY city, region
        ORDER BY net_profit DESC
        LIMIT 5;
    """,
    "3. Return Rate by Payment Method": """
        SELECT 
            payment_method,
            COUNT(order_id) AS total_orders,
            SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) AS returned_orders,
            ROUND(SUM(CASE WHEN order_status = 'Returned' THEN 1 ELSE 0 END) * 100.0 / COUNT(order_id), 2) AS return_rate_pct
        FROM sales
        GROUP BY payment_method
        ORDER BY return_rate_pct DESC;
    """
}

# 3. Execute and print results
for title, query in queries.items():
    print(f"\n=== {title} ===")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))

conn.close()