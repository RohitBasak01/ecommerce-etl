import pandas as pd

# Read CSV files
users = pd.read_csv("users.csv")
products = pd.read_csv("products.csv")
orders = pd.read_csv("orders.csv")

# Check first few rows
print(users.head())
print(products.head())
print(orders.head())

# 1. Add total column to orders
orders['total'] = orders['quantity'] * orders['price']

# 2. Daily revenue
daily_revenue = orders.groupby('order_date')['total'].sum().reset_index()

# 3. Top 5 products by revenue
top_products = orders.groupby('product_id')['total'].sum().sort_values(ascending=False).head(5).reset_index()

# Optional: Join product names for top products
top_products = top_products.merge(products[['product_id', 'product_name']], on='product_id')

import sqlite3

# Connect to SQLite database (creates file if it doesn't exist)
conn = sqlite3.connect("ecommerce.db")

# Load data into database tables
daily_revenue.to_sql("daily_revenue", conn, if_exists='replace', index=False)
top_products.to_sql("top_products", conn, if_exists='replace', index=False)

conn.close()
print("ETL load completed!")
