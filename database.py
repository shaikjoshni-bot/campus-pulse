
import sqlite3
import pandas as pd
import json
from pathlib import Path

DB_PATH = Path(__file__).parent / "campus_pulse.db"


def create_connection():
    return sqlite3.connect(DB_PATH)


def create_tables():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            transaction_id TEXT PRIMARY KEY,
            order_date TEXT,
            order_time TEXT,
            item TEXT,
            category TEXT,
            quantity INTEGER,
            unit_price REAL,
            sold_quantity INTEGER,
            prepared_quantity INTEGER,
            time_slot TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            feedback_id TEXT PRIMARY KEY,
            order_date TEXT,
            item TEXT,
            rating REAL,
            wait_minutes REAL,
            comment TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            item_id INTEGER PRIMARY KEY,
            item TEXT,
            category TEXT,
            standard_price REAL,
            is_vegetarian INTEGER
        )
    """)

    conn.commit()
    conn.close()


def insert_sales(df):
    conn = create_connection()
    df = df.copy()
    df["order_date"] = df["order_date"].astype(str)

    df.to_sql("sales", conn, if_exists="replace", index=False)
    conn.close()


def insert_feedback(df):
    conn = create_connection()
    df = df.copy()
    df["order_date"] = df["order_date"].astype(str)

    df.to_sql("feedback", conn, if_exists="replace", index=False)
    conn.close()


def insert_menu(menu_data):
    conn = create_connection()

    menu_df = pd.DataFrame(menu_data)
    menu_df["is_vegetarian"] = (
        menu_df["is_vegetarian"].astype(int)
    )

    menu_df.to_sql("menu", conn, if_exists="replace", index=False)
    conn.close()


if __name__ == "__main__":
    from file_loader import load_sales, load_feedback, load_menu
    from cleaning import clean_sales, clean_feedback

    sales = clean_sales(load_sales())
    feedback = clean_feedback(load_feedback())
    menu = load_menu()

    create_tables()
    insert_sales(sales)
    insert_feedback(feedback)
    insert_menu(menu)

    print("Database created successfully!")
    print("Sales records:", len(sales))
    print("Feedback records:", len(feedback))
    print("Menu records:", len(menu))
