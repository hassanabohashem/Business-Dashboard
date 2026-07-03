"""Compute business KPIs and render static dashboard charts.

Produces PNGs in outputs/ that mirror the visuals you'd build in Power BI:
revenue/profit by category, sales by region, monthly trend, discount-vs-profit.

Usage:
    python src/analysis.py
"""
from __future__ import annotations
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "outputs")


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["Order Date", "Ship Date"])
    df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)
    return df


def kpis(df: pd.DataFrame) -> dict:
    return {
        "total_sales": round(df["Sales"].sum(), 2),
        "total_profit": round(df["Profit"].sum(), 2),
        "profit_margin_pct": round(df["Profit"].sum() / df["Sales"].sum() * 100, 2),
        "total_orders": df["Order ID"].nunique(),
        "avg_discount_pct": round(df["Discount"].mean() * 100, 2),
    }


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    df = load_data(os.path.join(HERE, "data", "superstore.csv"))

    k = kpis(df)
    print("=== Business KPIs ===")
    for key, val in k.items():
        print(f"  {key:18s}: {val:,}")
    pd.Series(k).to_csv(os.path.join(OUT, "kpis.csv"))

    by_cat = df.groupby("Category")[["Sales", "Profit"]].sum()
    by_cat.plot(kind="bar"); plt.title("Sales & Profit by Category")
    plt.ylabel("USD"); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "sales_profit_by_category.png"), dpi=120); plt.close()

    df.groupby("Region")["Sales"].sum().sort_values().plot(kind="barh", color="teal")
    plt.title("Sales by Region"); plt.xlabel("USD"); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "sales_by_region.png"), dpi=120); plt.close()

    df.groupby("Year-Month")["Sales"].sum().plot(marker="o")
    plt.title("Monthly Sales Trend"); plt.ylabel("USD"); plt.xticks(rotation=45)
    plt.tight_layout(); plt.savefig(os.path.join(OUT, "monthly_sales_trend.png"), dpi=120); plt.close()

    plt.scatter(df["Discount"], df["Profit"], alpha=0.3, s=10)
    plt.title("Discount vs Profit"); plt.xlabel("Discount"); plt.ylabel("Profit")
    plt.axhline(0, color="red", lw=0.8); plt.tight_layout()
    plt.savefig(os.path.join(OUT, "discount_vs_profit.png"), dpi=120); plt.close()
    print(f"Saved KPIs + charts -> {OUT}")


if __name__ == "__main__":
    main()
