
import pandas as pd

VALID_CATEGORIES = ["Meals", "Snacks", "Beverages"]
VALID_TIME_SLOTS = ["Breakfast", "Lunch", "Evening"]


def clean_sales(df):
    df = df.copy()

    df = df.drop_duplicates(subset=["transaction_id"])

    required = [
        "transaction_id", "order_date", "item",
        "category", "quantity", "unit_price",
        "sold_quantity", "prepared_quantity", "time_slot"
    ]

    df = df.dropna(subset=required)

    df["item"] = df["item"].astype(str).str.strip().str.title()
    df["category"] = df["category"].astype(str).str.strip().str.title()
    df["time_slot"] = df["time_slot"].astype(str).str.strip().str.title()

    numeric_columns = [
        "quantity", "unit_price",
        "sold_quantity", "prepared_quantity"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=numeric_columns)

    df = df[
        (df["quantity"] >= 0) &
        (df["unit_price"] >= 0) &
        (df["sold_quantity"] >= 0) &
        (df["prepared_quantity"] >= 0)
    ]

    df = df[df["category"].isin(VALID_CATEGORIES)]
    df = df[df["time_slot"].isin(VALID_TIME_SLOTS)]

    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    df = df.dropna(subset=["order_date"])

    return df


def clean_feedback(df):
    df = df.copy()

    df = df.drop_duplicates(subset=["feedback_id"])

    df = df.dropna(
        subset=[
            "feedback_id", "order_date", "item",
            "rating", "wait_minutes"
        ]
    )

    df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
    df["wait_minutes"] = pd.to_numeric(
        df["wait_minutes"], errors="coerce"
    )

    df = df.dropna(subset=["rating", "wait_minutes"])

    df = df[
        df["rating"].between(1, 5) &
        (df["wait_minutes"] >= 0)
    ]

    df["item"] = df["item"].astype(str).str.strip().str.title()

    df["order_date"] = pd.to_datetime(
        df["order_date"], errors="coerce"
    )

    df = df.dropna(subset=["order_date"])

    return df


if __name__ == "__main__":
    from file_loader import load_sales, load_feedback

    sales = load_sales()
    feedback = load_feedback()

    clean_sales_data = clean_sales(sales)
    clean_feedback_data = clean_feedback(feedback)

    print("\nOriginal sales rows:", len(sales))
    print("Cleaned sales rows:", len(clean_sales_data))

    print("\nOriginal feedback rows:", len(feedback))
    print("Cleaned feedback rows:", len(clean_feedback_data))

    print("\nCleaned Sales Preview:")
    print(clean_sales_data.head())

    print("\nCleaned Feedback Preview:")
    print(clean_feedback_data.head())

    print("\nData cleaning completed successfully!")
