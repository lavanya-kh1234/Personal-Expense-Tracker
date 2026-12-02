
import random
from storage import (
    initialize_files,
    save_transaction,
    load_transactions
)
from auth import create_account

initialize_files()

random.seed(42)

# Dummy user accounts
users = ["student02", "student03", "student04"]

for username in users:
    create_account(username, "12345678")

# Expense categories
categories = (
    "Food",
    "Travel",
    "Shopping",
    "Entertainment",
    "Education",
    "Health",
    "Other"
)

months = ["2026-09", "2026-10", "2026-11"]


def generate_records():
    if load_transactions():
        print("Transaction records already exist.")
        return

    for i in range(100):
        username = random.choice(users)
        month = random.choice(months)
        day = random.randint(1, 28)
        date = f"{month}-{day:02d}"

        if i % 5 == 0:
            transaction_type = "Income"
            category = "Pocket Money"
            amount = random.randint(3000, 8000)

        else:
            transaction_type = "Expense"
            category = random.choice(categories)
            amount = random.randint(50, 1500)

        save_transaction(
            username,
            date,
            transaction_type,
            category,
            amount
        )

    print("100 dummy transactions generated successfully!")
    print("Income records: 20")
    print("Expense records: 80")
    print("Expense categories: 7")
    print("Months covered: September to November 2026")
    print("Data saved in transactions.csv")


if __name__ == "__main__":
    generate_records()
