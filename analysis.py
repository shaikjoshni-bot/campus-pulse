
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "campus_pulse.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def total_revenue():
    conn = get_connection()

    query = """
        SELECT SUM(sold_quantity * unit_price)
        FROM sales
    """

    result = conn.execute(query).fetchone()[0]
    conn.close()

    return result


def top_selling_items():
    conn = get_connection()

    query = """
        SELECT item, SUM(sold_quantity) AS total_sold
        FROM sales
        GROUP BY item
        ORDER BY total_sold DESC
        LIMIT 5
    """

    result = conn.execute(query).fetchall()
    conn.close()

    return result


def category_sales():
    conn = get_connection()

    query = """
        SELECT category, SUM(sold_quantity) AS total_sold
        FROM sales
        GROUP BY category
        ORDER BY total_sold DESC
    """

    result = conn.execute(query).fetchall()
    conn.close()

    return result


def average_feedback():
    conn = get_connection()

    query = """
        SELECT AVG(rating), AVG(wait_minutes)
        FROM feedback
    """

    result = conn.execute(query).fetchone()
    conn.close()

    return result


def unsold_quantity():
    conn = get_connection()

    query = """
        SELECT item,
               SUM(prepared_quantity - sold_quantity) AS unsold
        FROM sales
        GROUP BY item
        ORDER BY unsold DESC
    """

    result = conn.execute(query).fetchall()
    conn.close()

    return result


if __name__ == "__main__":
    print("\n========== CAMPUS PULSE ANALYSIS ==========")

    print("\n1. Total Revenue:")
    print("Rs.", total_revenue())

    print("\n2. Top Selling Items:")
    for item in top_selling_items():
        print(item)

    print("\n3. Category-wise Sales:")
    for category in category_sales():
        print(category)

    print("\n4. Average Feedback and Waiting Time:")
    rating, waiting = average_feedback()
    print("Average Rating:", round(rating, 2))
    print("Average Waiting Time:", round(waiting, 2), "minutes")

    print("\n5. Unsold Quantity:")
    for item in unsold_quantity():
        print(item)
