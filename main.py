# Main entry point of the Personal Expense Tracker application.
# Handles user interaction and navigation between project modules.
from datetime import datetime

from models import Income, Expense, InvalidAmountError

from storage import (
    initialize_files,
    save_transaction,
    load_json,
    USER_FILE
)

from auth import register_user, login, setup_admin

from analysis import (
    get_data,
    monthly_summary,
    category_summary,
    expense_statistics,
    generate_charts
)

from budget import set_budget, check_budget


CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Entertainment",
    "Education",
    "Health",
    "Other"
]


def add_transaction(username, transaction_type):
    try:
        date = input("Enter date (YYYY-MM-DD): ").strip()
        date = datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d")

        if transaction_type == "Expense":
            print("\n===== EXPENSE CATEGORIES =====")

            for i, category in enumerate(CATEGORIES, 1):
                print(f"{i}. {category}")

            choice = int(input("Select category: "))

            if not 1 <= choice <= len(CATEGORIES):
                print("Invalid category!")
                return

            category = CATEGORIES[choice - 1]

        else:
            category = input("Enter income source: ").strip()

            if not category:
                print("Income source cannot be empty.")
                return

        amount = float(input("Enter amount: Rs. "))

        if not 0 < amount < float("inf"):
            raise InvalidAmountError("Amount must be positive and finite")

        if transaction_type == "Income":
            transaction = Income(date, category, amount)
        else:
            transaction = Expense(date, category, amount)

        save_transaction(
            username,
            transaction.date,
            transaction_type,
            transaction.category,
            transaction.get_amount()
        )

        print(f"{transaction_type} added successfully!")

    except (ValueError, InvalidAmountError) as error:
        print("Invalid input:", error)


def view_transactions(username=None):
    df = get_data(username)

    print("\n===== TRANSACTION HISTORY =====")

    if df.empty:
        print("No transactions found.")
        return

    columns = [
        "username",
        "date",
        "type",
        "category",
        "amount"
    ]

    print(df[columns].to_string(index=False))


def monthly_category_report(username=None):
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        month = datetime.strptime(month, "%Y-%m").strftime("%Y-%m")
        category_summary(username, month)

    except ValueError:
        print("Invalid month format!")


def user_dashboard(username):
    while True:
        print("\n===== USER DASHBOARD =====")
        print(f"Welcome, {username}")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View My Transactions")
        print("4. Monthly Summary")
        print("5. Monthly Category-wise Expenses")
        print("6. Expense Statistics")
        print("7. Set Monthly Budget")
        print("8. Check Budget and Advice")
        print("9. Generate Charts")
        print("10. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            add_transaction(username, "Income")

        elif choice == "2":
            add_transaction(username, "Expense")

        elif choice == "3":
            view_transactions(username)

        elif choice == "4":
            monthly_summary(username)

        elif choice == "5":
            monthly_category_report(username)

        elif choice == "6":
            expense_statistics(username)

        elif choice == "7":
            set_budget(username)

        elif choice == "8":
            check_budget(username)

        elif choice == "9":
            generate_charts(username)

        elif choice == "10":
            print("Logged out successfully!")
            break

        else:
            print("Invalid choice!")


def admin_dashboard(username):
    while True:
        print("\n===== ADMIN DASHBOARD =====")
        print(f"Welcome, {username}")
        print("1. View Registered Users")
        print("2. View All Transactions")
        print("3. Overall Monthly Summary")
        print("4. Overall Category-wise Expenses")
        print("5. Monthly Category-wise Report")
        print("6. Overall Expense Statistics")
        print("7. Generate Overall Charts")
        print("8. Logout")

        choice = input("Enter choice: ")

        if choice == "1":
            users = load_json(USER_FILE)

            print("\n===== REGISTERED USERS =====")

            for name, details in users.items():
                print(f"Username: {name}, Role: {details['role']}")

            print(f"Total Accounts: {len(users)}")

        elif choice == "2":
            view_transactions()

        elif choice == "3":
            monthly_summary()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            monthly_category_report()

        elif choice == "6":
            expense_statistics()

        elif choice == "7":
            generate_charts()

        elif choice == "8":
            print("Admin logged out successfully!")
            break

        else:
            print("Invalid choice!")


def main():
    initialize_files()
    setup_admin()

    while True:
        print("\n================================")
        print(" PERSONAL EXPENSE TRACKER")
        print("================================")
        print("1. Register User")
        print("2. User Login")
        print("3. Admin Login")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_user()

        elif choice == "2":
            username = login("user")

            if username:
                user_dashboard(username)

        elif choice == "3":
            username = login("admin")

            if username:
                admin_dashboard(username)

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
