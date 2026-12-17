import requests
from dataclasses import dataclass
from datetime import date

# tuple so the categories can't get changed by accident
CATEGORIES = ("Food", "Rent", "Freelance", "Utilities", "Entertainment")

# free API, rates are based on USD
RATES_URL = "https://open.er-api.com/v6/latest/USD"


@dataclass
class Transaction:
    # dataclass writes __init__ for us
    amount: float
    category: str
    transaction_type: str  # "income" or "expense"
    date: str

    def __str__(self):
        # how a transaction prints in the history
        return (f"{self.date} | {self.transaction_type.upper()} | "
                f"{self.category} | ${self.amount:.2f}")


class BudgetManager:
    def __init__(self):
        self.transactions = []

    def total(self, kind):
        # sum of all transactions of one type ("income" or "expense")
        return sum(t.amount for t in self.transactions
                   if t.transaction_type == kind)

    @property
    def balance(self):
        # income - expenses
        return self.total("income") - self.total("expense")

    def unique_categories(self):
        # set removes the duplicates
        return {t.category for t in self.transactions}


def fetch_exchange_rates():
    # get the rates from the API, return None if something goes wrong
    try:
        response = requests.get(RATES_URL, timeout=10)
        response.raise_for_status()  # errors out on a bad status code
        data = response.json()
    except requests.exceptions.RequestException as error:
        # no internet, timeout, etc.
        print(f"API Error: {error}")
        return None

    # API says "success" if the request worked
    if data.get("result") != "success":
        print("Failed to retrieve exchange rates.")
        return None

    return data["rates"]


def convert_balance(balance):
    rates = fetch_exchange_rates()
    if rates is None:
        return  # API failed, nothing to convert with

    currency = input("Enter target currency code (EUR, GBP, CAD, JPY): ").upper()
    if currency not in rates:
        print("Currency not found.")
        return

    # balance is in USD so just multiply by the rate
    print(f"\nCurrent Balance (USD): ${balance:.2f}")
    print(f"Converted Balance ({currency}): {balance * rates[currency]:.2f}")


def create_transaction():
    # asks for the info and returns a Transaction, or None if the input is bad

    # amount has to be a number and more than 0
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount entered.")
        return None
    if amount <= 0:
        print("Amount must be greater than zero.")
        return None

    # category has to be one from the list
    print("\nAvailable Categories:")
    for category in CATEGORIES:
        print("-", category)

    category = input("Enter category: ").title()  # so "food" still works
    if category not in CATEGORIES:
        print("Invalid category.")
        return None

    # type has to be income or expense
    transaction_type = input("Enter type (income/expense): ").lower()
    if transaction_type not in ("income", "expense"):
        print("Invalid transaction type.")
        return None

    # date is set automatically to today
    return Transaction(amount, category, transaction_type,
                       date.today().isoformat())


def main():
    manager = BudgetManager()

    # menu keeps looping until the user picks 6
    while True:
        print("\n======== FINANCIAL TRACKER ========")
        print("1. Log New Transaction")
        print("2. View Transactions")
        print("3. View Current Balance")
        print("4. Convert Balance to Currency")
        print("5. View Unique Categories")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            # only saves it if the input was valid
            transaction = create_transaction()
            if transaction:
                manager.transactions.append(transaction)
                print("Transaction added successfully.")

        elif choice == "2":
            if manager.transactions:
                print("\n--- Transaction History ---")
                for t in manager.transactions:
                    print(t)
            else:
                print("\nNo transactions recorded.\n")

        elif choice == "3":
            print("\n--- Financial Summary ---")
            print(f"Total Income: ${manager.total('income'):.2f}")
            print(f"Total Expenses: ${manager.total('expense'):.2f}")
            print(f"Net Balance: ${manager.balance:.2f}")

        elif choice == "4":
            convert_balance(manager.balance)

        elif choice == "5":
            categories = manager.unique_categories()
            if categories:
                print("\nUnique Categories Used:")
                for category in sorted(categories):  # sorted so the order is consistent
                    print(category)
            else:
                print("No categories available.")

        elif choice == "6":
            print("Exiting Financial Tracker...")
            break  # ends the loop

        else:
            print("Invalid menu option. Try again.")


# only runs main() if this file is run directly
if __name__ == "__main__":
    main()
