class InvalidAmountError(Exception):
    pass


class Transaction:
    def __init__(self, date, category, amount):
        self.date = date
        self.category = category

        if amount <= 0:
            raise InvalidAmountError("Amount must be positive")

        self.__amount = amount

    def get_amount(self):
        return self.__amount

    def balance_effect(self):
        return 0


class Income(Transaction):
    def balance_effect(self):
        return self.get_amount()


class Expense(Transaction):
    def balance_effect(self):
        return -self.get_amount()


# Testing the classes
if __name__ == "__main__":
    income = Income("2026-12-02", "Pocket Money", 5000)
    expense = Expense("2026-12-02", "Food", 250)

    print(f"Income: Rs. {income.balance_effect():.2f}")
    print(f"Expense: Rs. {expense.get_amount():.2f}")
    print(f"Balance: Rs. {income.balance_effect() + expense.balance_effect():.2f}")