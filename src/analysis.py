import pandas as pd

def preprocess(df):
    df["Date"] = pd.to_datetime(df["Date"])
    df.dropna(inplace=True)

    df["Month"] = df["Date"].dt.to_period("M")
    return df

def category_analysis(df):
    return df.groupby("Category")["Amount"].sum()

def monthly_analysis(df):
    return df.groupby("Month")["Amount"].sum()

def payment_analysis(df):
    return df.groupby("Payment_Method")["Amount"].sum()