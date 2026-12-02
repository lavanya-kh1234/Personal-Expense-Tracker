
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def get_data(username=None):
    df = pd.read_csv("transactions.csv")

    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.strftime("%Y-%m")

    if username is not None:
        df = df[df["username"] == username]

    return df


def monthly_summary(username=None):
    df = get_data(username)

    summary = df.pivot_table(
        index="month",
        columns="type",
        values="amount",
        aggfunc="sum",
        fill_value=0
    )

    summary = summary.reindex(
        columns=["Income", "Expense"],
        fill_value=0
    )

    summary["Balance"] = (
        summary["Income"] - summary["Expense"]
    )

    print("\n===== MONTHLY SUMMARY =====")
    print(summary.to_string())

    return summary


def category_summary(username=None, month=None):
    df = get_data(username)

    expenses = df[df["type"] == "Expense"]

    if month is not None:
        expenses = expenses[expenses["month"] == month]

    summary = expenses.groupby("category")["amount"].sum()
    summary = summary.sort_values(ascending=False)

    print("\n===== CATEGORY-WISE EXPENSES =====")
    print(summary.to_string())
    print(f"\nTotal Expenses: Rs. {summary.sum():.2f}")

    return summary


def expense_statistics(username=None):
    df = get_data(username)

    expenses = df[df["type"] == "Expense"]["amount"]
    amounts = expenses.to_numpy()

    print("\n===== EXPENSE STATISTICS =====")

    if len(amounts) == 0:
        print("No expenses found.")
        return

    print(f"Total Expense: Rs. {np.sum(amounts):.2f}")
    print(f"Average Expense: Rs. {np.mean(amounts):.2f}")
    print(f"Median Expense: Rs. {np.median(amounts):.2f}")
    print(f"Highest Expense: Rs. {np.max(amounts):.2f}")
    print(f"Lowest Expense: Rs. {np.min(amounts):.2f}")
    print(f"Standard Deviation: {np.std(amounts):.2f}")


def generate_charts(username=None):
    monthly = monthly_summary(username)
    categories = category_summary(username)

    if monthly.empty or categories.empty:
        print("Not enough data to generate charts.")
        return

    # Chart 1: Category-wise Pie Chart
    plt.figure(figsize=(8, 6))
    plt.pie(
        categories.values,
        labels=categories.index,
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Category-wise Expenses")
    plt.tight_layout()
    plt.savefig("category_pie_chart.png")
    plt.close()

    # Chart 2: Monthly Income vs Expenses
    monthly[["Income", "Expense"]].plot(
        kind="bar",
        figsize=(9, 5),
        color=["seagreen", "salmon"]
    )
    plt.title("Monthly Income vs Expenses")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("monthly_bar_chart.png")
    plt.close()

    # Chart 3: Monthly Expense Trend
    plt.figure(figsize=(8, 5))
    plt.plot(
        monthly.index,
        monthly["Expense"],
        marker="o",
        color="royalblue"
    )
    plt.title("Monthly Expense Trend")
    plt.xlabel("Month")
    plt.ylabel("Expenses (Rs.)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("expense_line_chart.png")
    plt.close()

        # Chart 4: Expense Histogram
    df = get_data(username)
    expenses = df[df["type"] == "Expense"]["amount"]

    plt.figure(figsize=(8, 5))
    plt.hist(expenses, bins=10, color="skyblue", edgecolor="black")
    plt.title("Expense Distribution")
    plt.xlabel("Expense Amount (Rs.)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig("expense_histogram.png")
    plt.close()

    # Chart 5: Income vs Expense Line Chart
    plt.figure(figsize=(9, 5))
    plt.plot(monthly.index, monthly["Income"],
             marker="o", color="green", label="Income")
    plt.plot(monthly.index, monthly["Expense"],
             marker="o", color="red", label="Expense")
    plt.title("Monthly Income vs Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("income_expense_line_chart.png")
    plt.close()

    print("\nFive charts generated successfully!")


if __name__ == "__main__":
    monthly_summary()
    category_summary()
    expense_statistics()
    generate_charts()
