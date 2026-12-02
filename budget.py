
from storage import load_json, save_json
from analysis import get_data
from datetime import datetime

BUDGET_FILE = "budgets.json"


def set_budget(username):
    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
        amount = float(input("Enter monthly budget: Rs. "))

        if not 0 < amount < float("inf"):
            print("Budget must be positive and finite.")
            return

        budgets = load_json(BUDGET_FILE)

        if username not in budgets:
            budgets[username] = {}

        budgets[username][month] = amount

        save_json(BUDGET_FILE, budgets)

        print("Monthly budget saved successfully!")

    except ValueError:
        print("Invalid month or budget amount!")


def check_budget(username):
    month = input("Enter month (YYYY-MM): ").strip()

    budgets = load_json(BUDGET_FILE)

    if month not in budgets.get(username, {}):
        print("No budget set for this month.")
        return

    budget = budgets[username][month]

    df = get_data(username)

    expenses = df[
        (df["type"] == "Expense") &
        (df["month"] == month)
    ]

    spent = expenses["amount"].sum()
    remaining = budget - spent
    percentage = (spent / budget) * 100

    print("\n===== BUDGET REPORT =====")
    print(f"Month: {month}")
    print(f"Monthly Budget: Rs. {budget:.2f}")
    print(f"Total Expenses: Rs. {spent:.2f}")
    print(f"Remaining Budget: Rs. {remaining:.2f}")
    print(f"Budget Used: {percentage:.2f}%")

    if spent > budget:
        print("WARNING: You have exceeded your budget!")

    elif percentage >= 80:
        print("CAUTION: You are close to your budget limit.")

    else:
        print("GOOD: Your expenses are within budget.")

    print("\n===== SPENDING ADVICE =====")

    if not expenses.empty:
        categories = expenses.groupby("category")["amount"].sum()
        highest = categories.idxmax()

        print(f"Highest spending category: {highest}")
        print(f"Amount spent: Rs. {categories.max():.2f}")
        print(f"Review your spending on {highest}.")


if __name__ == "__main__":
    username = "student02"

    set_budget(username)
    check_budget(username)
