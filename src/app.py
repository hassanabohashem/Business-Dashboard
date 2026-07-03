"""Interactive business performance dashboard.

Run with:
    streamlit run src/app.py

Provides KPI cards and interactive filters by Region / Category / Segment,
the Python equivalent of the Power BI dashboard described in the README.
"""
from __future__ import annotations
import os
import pandas as pd
import streamlit as st

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(HERE, "data", "superstore.csv")


@st.cache_data
def load():
    df = pd.read_csv(DATA, parse_dates=["Order Date", "Ship Date"])
    df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df


def main() -> None:
    st.set_page_config(page_title="Business Performance Dashboard", layout="wide")
    st.title("Business Performance Dashboard")
    df = load()

    with st.sidebar:
        st.header("Filters")
        regions = st.multiselect("Region", sorted(df["Region"].unique()), sorted(df["Region"].unique()))
        cats = st.multiselect("Category", sorted(df["Category"].unique()), sorted(df["Category"].unique()))
        segs = st.multiselect("Segment", sorted(df["Segment"].unique()), sorted(df["Segment"].unique()))

    f = df[df["Region"].isin(regions) & df["Category"].isin(cats) & df["Segment"].isin(segs)]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Sales", f"${f['Sales'].sum():,.0f}")
    c2.metric("Total Profit", f"${f['Profit'].sum():,.0f}")
    margin = f["Profit"].sum() / f["Sales"].sum() * 100 if len(f) else 0
    c3.metric("Profit Margin", f"{margin:.1f}%")
    c4.metric("Orders", f"{f['Order ID'].nunique():,}")

    left, right = st.columns(2)
    left.subheader("Sales by Category")
    left.bar_chart(f.groupby("Category")["Sales"].sum())
    right.subheader("Sales by Region")
    right.bar_chart(f.groupby("Region")["Sales"].sum())

    st.subheader("Monthly Sales Trend")
    st.line_chart(f.groupby("Year-Month")["Sales"].sum())

    st.subheader("Top Sub-Categories by Profit")
    st.dataframe(f.groupby("Sub-Category")["Profit"].sum().sort_values(ascending=False).head(10))


if __name__ == "__main__":
    main()
