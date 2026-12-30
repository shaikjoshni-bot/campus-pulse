
import sqlite3
import matplotlib.pyplot as plt
from pathlib import Path

DB_PATH = Path(__file__).parent / "campus_pulse.db"
CHART_DIR = Path(__file__).parent / "charts"

CHART_DIR.mkdir(exist_ok=True)


def get_connection():
    return sqlite3.connect(DB_PATH)


def plot_top_selling_items():
    conn = get_connection()

    query = """
        SELECT item, SUM(sold_quantity) AS total_sold
        FROM sales
        GROUP BY item
        ORDER BY total_sold DESC
    """

    data = conn.execute(query).fetchall()
    conn.close()

    items = [row[0] for row in data]
    quantities = [row[1] for row in data]

    plt.figure(figsize=(9, 5))
    plt.bar(items, quantities)
    plt.title("Top Selling Food Items")
    plt.xlabel("Food Items")
    plt.ylabel("Quantity Sold")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "top_selling_items.png")
    plt.close()


def plot_category_sales():
    conn = get_connection()

    query = """
        SELECT category, SUM(sold_quantity)
        FROM sales
        GROUP BY category
    """

    data = conn.execute(query).fetchall()
    conn.close()

    categories = [row[0] for row in data]
    quantities = [row[1] for row in data]

    plt.figure(figsize=(7, 5))
    plt.bar(categories, quantities)
    plt.title("Category-wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Quantity Sold")
    plt.tight_layout()
    plt.savefig(CHART_DIR / "category_sales.png")
    plt.close()


def plot_unsold_quantity():
    conn = get_connection()

    query = """
        SELECT item,
               SUM(prepared_quantity - sold_quantity)
        FROM sales
        GROUP BY item
    """

    data = conn.execute(query).fetchall()
    conn.close()

    items = [row[0] for row in data]
    unsold = [row[1] for row in data]

    plt.figure(figsize=(9, 5))
    plt.bar(items, unsold)
    plt.title("Unsold Quantity by Food Item")
    plt.xlabel("Food Items")
    plt.ylabel("Unsold Quantity")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(CHART_DIR / "unsold_quantity.png")
    plt.close()


if __name__ == "__main__":
    plot_top_selling_items()
    plot_category_sales()
    plot_unsold_quantity()

    print("All visualizations created successfully!")
    print("Charts saved inside the charts folder.")
