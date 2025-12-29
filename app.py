import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Business Analytics Dashboard", layout="wide")

# Title
st.title("📊 Business Performance Analytics Dashboard")

# Load data
df = pd.read_csv("data/sales_data.csv")

# KPIs
total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
avg_discount = df['Discount'].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Avg Discount", round(avg_discount, 2))

st.divider()

# Region-wise Sales
st.subheader("📍 Sales by Region")
region_sales = df.groupby('Region')['Sales'].sum()
st.bar_chart(region_sales)

# Category-wise Sales
st.subheader("📦 Sales by Category")
category_sales = df.groupby('Category')['Sales'].sum()

fig1, ax1 = plt.subplots()
ax1.pie(category_sales, labels=category_sales.index, autopct='%1.1f%%')
ax1.set_title("Category-wise Sales Distribution")
st.pyplot(fig1)

# Discount vs Profit
st.subheader("💸 Discount vs Profit")
fig2, ax2 = plt.subplots()
ax2.scatter(df['Discount'], df['Profit'])
ax2.set_xlabel("Discount")
ax2.set_ylabel("Profit")
st.pyplot(fig2)

# Loss-making Sub-categories
st.subheader("📉 Loss-Making Sub-Categories")
loss_subcat = df.groupby('Sub-Category')['Profit'].sum().sort_values().head(10)
st.bar_chart(loss_subcat)
