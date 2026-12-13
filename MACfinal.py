import requests
from datetime import datetime

# Immutable tuple categories
CATEGORIES = (
    "Food",
    "Rent",
    "Freelance",
    "Utilities",
    "Entertainment"
)

class transaction:

    def __init__(self, amount, category, transaction_type, date):
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date

    def __str__(self):
        return (
            f"{self.date} | "
            f"{self.transaction_type.upper()} | "
            f"{self.category} | "
            f"{self.amount:.2f}"
        )

class budget_manager:

    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transaction.append(transaction)

    def view_transactions(self):
        if not self.transactions:
            print("\nNo transactions recorded. \n")
            return

        