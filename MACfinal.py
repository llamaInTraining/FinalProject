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

        print("\n--- Transaction History ---")
        for transaction in self.transactions:
            print(transaction)

    def calculate_total_income(self):
        return sum(
            transaction.amount
            for transaction in self.transactions
            if transaction.transaction_type == "income"
        )

    def calculate_balance(self):
        return(
            self.calculate_total_income()
            - self.calculate_total_expenses()

        )

    def get_unique_categories(self):
        #returns a set of unique categories used
        return {
            transaction.category
            for transaction in self.transactions

        }

    def get_unique_dates(self):
        #returns a set of unique transaction dates.

        return {
            transaction.date
            for transaction in self.transactions
        }

    def fetch_exchange_rates(self):
        #fetches live exchange rates from public API

        url = "https://open.er-api.com/v6/latest/USD"

        try: 
            response = request.get(url, timeout=10)
            response.raise_for_status()

            data = response.json()

            if data["result"] != "success":
                print("Failed to retrieve exchange rates.")
                return None

            return data["rates"]
        except requests.execptions.RequestException as error:
            print(f"API Error: {error}")
            return None