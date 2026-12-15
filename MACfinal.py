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

class Transaction:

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
            f"${self.amount:.2f}"
        )

class BudgetManager:

    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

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

    def calculate_total_expenses(self):
        return sum(
            transaction.amount
            for transaction in self.transactions
            if transaction.transaction_type == "expense"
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

def fetch_exchange_rates():
        #fetches live exchange rates from public API

    url = "https://open.er-api.com/v6/latest/USD"

    try: 
        response = requests.get(url, timeout=10)

        #print("status Code: ", response.status_code)
        response.raise_for_status()

        data = response.json()
        if data["result"] != "success":
            print("failed to retrieve exchznge rates.")
            return None

        return data["rates"]
        
    except requests.exceptions.RequestException as error:
        print(f"API Error: {error}")
        return None

def convert_balance(balance):
    #converts current balance into a selected currency.

     #print("convert_balance started")  

    rates = fetch_exchange_rates()

    #print("RATES ARE NONE")

    if rates is None:
        #print("rates are none")
        return

    currency = input("Enter target currency code (EUR, GBP, CAD, JPY):").upper()

    if currency not in rates:
        print("Currency not found.")
        return

    converted_amount = balance * rates[currency]

    print(f"\nCurrent Balance (USD): ${balance:.2f}")
    print(
        f"Converted Balance ({currency}): "
        f"{converted_amount:.2f}"
        )



def create_transaction():
    #collect transaction details and return a Transaction object.

    try:
        amount =  float(input("Enter amount: "))

        if amount <=0:
            print("Amount must be greater than zero.")
            return None

    except ValueError:
        print(("Invalid amount entered."))
        return None

    print("\nAvailable Categories: ")

    for category in CATEGORIES:
        print("-", category)

    category = input("Enter category: ").title()

    if category not in CATEGORIES:
        print("Invalid Category. ")
        return None

    transaction_type = input("Enter type (income/expenses): ").lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type.")
        return None

    date = datetime.now().strftime("%Y-%m-%d")

    return Transaction(
        amount,
        category, 
        transaction_type,
        date
    )

def main():
    #main program loop.

    manager  = BudgetManager()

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

            transaction = create_transaction()

            if transaction:
                manager.add_transaction(transaction)
                print("Transaction added successfully.")

        elif choice == "2":
            manager.view_transactions()

        elif choice == "3":

            income = manager.calculate_total_income()
            expenses = manager.calculate_total_expenses()
            balance = manager.calculate_balance()

            print("\n--- Financial Summary ---")
            print(f"Total Income: ${income:.2f}")
            print(f"Total Expenses: ${expenses:.2f}")
            print(f"Net Balance: ${balance:.2f}")

        elif choice == "4":

            balance = manager.calculate_balance()
            convert_balance(balance)

        elif choice == "5":

            categories = manager.get_unique_categories()

            if categories:
                print("\nUnique Categories Used:")
                for category in categories:
                    print(category)
            else:
                print("No categories available.")

        elif choice == "6":
            print("Exiting Financial Tracker...")
            break

        else:
            print("Invalid menu option. Try again.")


if __name__ == "__main__":
    main()

