import streamlit as st
import pandas as pd
import sqlite3

st.title("E-Commerce Analytics Dashboard")

conn = sqlite3.connect("ecommerce.db")

daily_revenue = pd.read_sql("SELECT * FROM daily_revenue", conn)
top_products = pd.read_sql("SELECT * FROM top_products", conn)

st.subheader("Daily Revenue")
st.line_chart(daily_revenue.set_index('order_date')['total'])

st.subheader("Top Products")
st.bar_chart(top_products.set_index('product_name')['total'])

conn.close()
