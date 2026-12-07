# E-Commerce Retail Sales Analysis (Python & SQL)

End-to-end data cleaning, relational querying, and business intelligence analysis on an Indian retail e-commerce dataset (**4,310 raw transactions** across 7 product categories and 6 payment channels).

## Project Pipeline
1. **Data Inspection (`inspect_data.py`)**: Audited raw schema, null counts, and duplicate entries using `pandas`.
2. **Data Cleaning (`clean_data.py`)**: Removed 110 blank/duplicate rows, standardized string casing, parsed mixed date formats to `YYYY-MM-DD`, and imputed missing numeric fields (`quantity`, `age`, `days_to_ship`, `discount_pct`), producing `cleaned_retail_sales.csv` (4,200 valid orders).
3. **SQL Analytics (`sql_analysis.py`)**: Loaded cleaned data into a SQLite database (`sales.db`) and executed aggregations to evaluate category margins, regional profitability, and return rates.
4. **Visualization (`visualize_data.py`)**: Generated publication-ready charts using `matplotlib` and `seaborn`.

## Key Business Insights

### 1. Category Revenue vs. Profit Margin
* **Electronics** generates the highest revenue (**₹14.81 Cr**) and total profit (**₹1.82 Cr**), operating on a thin **12.30%** profit margin.
* **Beauty** achieves the highest profit margin (**45.07%**), followed by **Books** (**37.05%**) and **Clothing** (**36.23%**).

![Revenue vs Profit by Category](images/category_revenue_profit.png)

### 2. Top Performing Cities
* **South India** leads net profitability, with **Kochi (₹42.70 Lakhs)**, **Chennai (₹39.35 Lakhs)**, and **Hyderabad (₹23.06 Lakhs)** ranking in the top five alongside **Amritsar (₹39.36 Lakhs)** and **Mumbai (₹23.55 Lakhs)**.

![Top 5 Cities by Net Profit](images/top_cities_profit.png)

### 3. Return Rates by Payment Method
* Card transactions show the highest return rates (**Credit Card: 15.81%**, **Debit Card: 15.37%**), whereas **Cash On Delivery** records the lowest return rate (**12.94%**).

![Return Rate by Payment Method](images/payment_return_rate.png)

## How to Run Locally
```bash
pip install pandas matplotlib seaborn
python clean_data.py
python sql_analysis.py
python visualize_data.py