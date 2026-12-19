# claude-practice

A small practice project: generate a fake sales dataset, analyze it with
pandas, and save a bar chart.

## What it does

`sales_analysis.py`:

1. Creates a fake dataset of 200 sales rows (date, product, quantity, sales).
2. Prints the total sales for each month.
3. Prints the top 5 products by total sales.
4. Saves a bar chart of monthly sales to `sales_by_month.png`.
5. Saves a bar chart of the top 5 products by total sales to `top_products.png`.

The data uses a fixed random seed, so you get the same numbers every run.

## How to run it

You need Python 3 installed.

1. Install the libraries:

   ```bash
   pip install -r requirements.txt
   ```

2. Run the script:

   ```bash
   python sales_analysis.py
   ```

You will see the tables printed in the terminal, and two new files will appear
in the project folder: `sales_by_month.png` and `top_products.png`.

## Make it your own

Open `sales_analysis.py` and change the values at the top, such as `NUM_ROWS`
(how many rows) or `SEED` (a different seed gives different fake data).
