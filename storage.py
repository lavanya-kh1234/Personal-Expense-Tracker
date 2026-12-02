
import csv
import json
import os
import uuid

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

TRANSACTION_FILE = os.path.join(BASE_DIR, "transactions.csv")
USER_FILE = os.path.join(BASE_DIR, "users.json")
BUDGET_FILE = os.path.join(BASE_DIR, "budgets.json")

FIELDS = [
    "transaction_id",
    "username",
    "date",
    "type",
    "category",
    "amount"
]


def initialize_files():
    if not os.path.exists(TRANSACTION_FILE):
        with open(TRANSACTION_FILE, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()

    for filename in [USER_FILE, BUDGET_FILE]:
        if not os.path.exists(filename):
            with open(filename, "w") as file:
                json.dump({}, file)


def save_transaction(username, date, transaction_type,
                     category, amount):

    transaction = {
        "transaction_id": str(uuid.uuid4()),
        "username": username,
        "date": date,
        "type": transaction_type,
        "category": category,
        "amount": amount
    }

    with open(TRANSACTION_FILE, "a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(transaction)


def load_transactions(username=None):
    with open(TRANSACTION_FILE, "r", newline="") as file:
        transactions = list(csv.DictReader(file))

    if username is not None:
        transactions = [
            t for t in transactions
            if t["username"] == username
        ]

    return transactions


def load_json(filename):
    with open(filename, "r") as file:
        return json.load(file)


def save_json(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


if __name__ == "__main__":
    initialize_files()
    print("Storage initialized successfully!")
    print("transactions.csv is ready")
    print("users.json is ready")
    print("budgets.json is ready")

