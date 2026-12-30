import pandas as pd
import json
from pathlib import Path

# Find the project data folder
DATA_DIR = Path(__file__).parent / "data"


def load_sales():
    """Read sales data from CSV."""
    file_path = DATA_DIR / "sales.csv"
    return pd.read_csv(file_path)


def load_feedback():
    """Read student feedback from CSV."""
    file_path = DATA_DIR / "feedback.csv"
    return pd.read_csv(file_path)


def load_menu():
    """Read menu data from JSON."""
    file_path = DATA_DIR / "menu.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


if __name__ == "__main__":

    sales = load_sales()
    feedback = load_feedback()
    menu = load_menu()

    print("\n--- SALES DATA ---")
    print(sales.head())

    print("\n--- FEEDBACK DATA ---")
    print(feedback.head())

    print("\n--- MENU DATA ---")
    print(menu)

    print("\nAll datasets loaded successfully!")