"""Generate a fake sales dataset, analyze it with pandas, and save two bar charts.

Run with:  python sales_analysis.py
"""

import matplotlib

matplotlib.use("Agg")  # draw to a file, no window needed
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

NUM_ROWS = 200
SEED = 42  # same seed -> same "random" data every run
CHART_FILE = "sales_by_month.png"
TOP_PRODUCTS_FILE = "top_products.png"

PRODUCTS = ["Laptop", "Phone", "Headphones", "Monitor", "Keyboard",
            "Mouse", "Webcam", "Tablet"]
# Rough price for each product so the fake data looks realistic.
PRICES = {"Laptop": 900, "Phone": 600, "Headphones": 120, "Monitor": 250,
          "Keyboard": 60, "Mouse": 25, "Webcam": 70, "Tablet": 400}


def make_dataset(n=NUM_ROWS, seed=SEED):
    """Return a DataFrame of n fake sales rows."""
    rng = np.random.default_rng(seed)
    days = pd.date_range("2025-01-01", "2025-12-31")
    product = rng.choice(PRODUCTS, size=n)
    quantity = rng.integers(1, 6, size=n)
    unit_price = np.array([PRICES[p] for p in product])
    return pd.DataFrame({
        "date": rng.choice(days, size=n),
        "product": product,
        "quantity": quantity,
        "sales": quantity * unit_price,
    }).sort_values("date").reset_index(drop=True)


def sales_by_month(df):
    """Total sales for each calendar month (Jan..Dec)."""
    monthly = df.groupby(df["date"].dt.month)["sales"].sum()
    monthly = monthly.reindex(range(1, 13), fill_value=0)
    monthly.index = pd.to_datetime(monthly.index, format="%m").strftime("%b")
    return monthly


def top_products(df, n=5):
    """The n products with the highest total sales."""
    return df.groupby("product")["sales"].sum().nlargest(n)


def save_chart(monthly, path=CHART_FILE):
    """Save a bar chart of monthly sales as a PNG."""
    fig, ax = plt.subplots(figsize=(9, 5), dpi=150)
    ax.bar(monthly.index, monthly.values, color="#257de0", width=0.7)
    ax.set_title("Total sales by month (2025)", loc="left", fontsize=14)
    ax.set_ylabel("Sales ($)")
    ax.yaxis.set_major_formatter(lambda x, _: f"{x:,.0f}")
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(left=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def save_top_products_chart(top, path=TOP_PRODUCTS_FILE):
    """Save a horizontal bar chart of the top products as a PNG."""
    top = top.sort_values()  # smallest first, so the biggest ends up on top
    fig, ax = plt.subplots(figsize=(9, 4.5), dpi=150)
    ax.barh(top.index, top.values, color="#257de0", height=0.6)
    ax.set_title("Top 5 products by total sales", loc="left", fontsize=14)
    ax.set_xlabel("Sales ($)")
    ax.xaxis.set_major_formatter(lambda x, _: f"{x:,.0f}")
    ax.grid(axis="x", alpha=0.25)
    ax.set_axisbelow(True)
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(bottom=False, left=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def main():
    df = make_dataset()
    print(f"Created {len(df)} rows. First 5:\n{df.head()}\n")

    monthly = sales_by_month(df)
    print("Total sales by month:")
    print(monthly.to_string(), "\n")

    top = top_products(df)
    print("Top 5 products by total sales:")
    print(top.to_string(), "\n")

    save_chart(monthly)
    print(f"Saved chart to {CHART_FILE}")
    save_top_products_chart(top)
    print(f"Saved chart to {TOP_PRODUCTS_FILE}")


if __name__ == "__main__":
    main()
