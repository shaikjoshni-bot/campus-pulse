
import unittest
import pandas as pd

from cleaning import clean_sales, clean_feedback


class TestCleaning(unittest.TestCase):

    def test_sales_removes_duplicates(self):
        data = pd.DataFrame({
            "transaction_id": [1, 1],
            "order_date": ["2026-12-30", "2026-12-30"],
            "order_time": ["09:00", "09:00"],
            "item": ["Tea", "Tea"],
            "category": ["Beverages", "Beverages"],
            "quantity": [2, 2],
            "unit_price": [10, 10],
            "sold_quantity": [2, 2],
            "prepared_quantity": [2, 2],
            "time_slot": ["Breakfast", "Breakfast"]
        })

        result = clean_sales(data)
        self.assertEqual(len(result), 1)

    def test_feedback_removes_invalid_rating(self):
        data = pd.DataFrame({
            "feedback_id": [1, 2],
            "order_date": ["2026-12-30", "2026-12-30"],
            "item": ["Tea", "Coffee"],
            "rating": [5, 8],
            "wait_minutes": [5, 6],
            "comment": ["Good", "Average"]
        })

        result = clean_feedback(data)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["rating"], 5)


if __name__ == "__main__":
    unittest.main()
