import streamlit as st
import pandas as pd

st.title("💰 Expense Tracker Dashboard")

df = pd.read_csv("data/expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.to_period("M")

st.subheader("Dataset Preview")
st.write(df.head())

# Category
st.subheader("Category Spending")
cat = df.groupby("Category")["Amount"].sum()
st.bar_chart(cat)

# Monthly
st.subheader("Monthly Trend")
mon = df.groupby("Month")["Amount"].sum()
st.line_chart(mon)

# Payment
st.subheader("Payment Method")
pay = df.groupby("Payment_Method")["Amount"].sum()
st.bar_chart(pay)

# Insights
st.subheader("Insights")
st.write("Top Category:", cat.idxmax())
st.write("Total Spend:", df["Amount"].sum())