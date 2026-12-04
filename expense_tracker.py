import csv
import os
from datetime import datetime
from collections import defaultdict

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def load_expenses():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()

    with open(FILE, "r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_expense(row):
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(row)


def add_expense():
    print("\n--- Add New Expense ---")

    try:
        date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()

        if not category or not description:
            print("Category and description cannot be empty.")
            return

        amount = float(input("Enter amount: "))

        if amount < 0:
            print("Negative amounts are not allowed.")
            return

        row = {
            "date": date,
            "category": category,
            "description": description,
            "amount": f"{amount:.2f}"
        }

        save_expense(row)
        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount. Please try again.")


def view_expenses(rows):
    print("\n--- All Expenses ---")

    if not rows:
        print("No expenses found.")
        return

    print(f"{'Date':<12} {'Category':<12} {'Description':<20} {'Amount':>10}")
    print("-" * 58)

    for row in rows:
        print(
            f"{row['date']:<12} "
            f"{row['category']:<12} "
            f"{row['description']:<20} "
            f"{float(row['amount']):>10.2f}"
        )


def filter_expenses():
    rows = load_expenses()

    print("\n1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Choose filter: ")

    if choice == "1":
        category = input("Enter category: ").strip()
        filtered = [
            r for r in rows
            if r["category"].lower() == category.lower()
        ]

    elif choice == "2":
        month = input("Enter month (YYYY-MM): ")

        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print("Invalid month format.")
            return

        filtered = [
            r for r in rows
            if r["date"].startswith(month)
        ]

    else:
        print("Invalid choice.")
        return

    view_expenses(filtered)


def show_summary():
    rows = load_expenses()

    if not rows:
        print("\nNo expenses available for summary.")
        return

    totals = defaultdict(float)

    for row in rows:
        totals[row["category"]] += float(row["amount"])

    print("\n--- Expense Summary ---")

    for category, total in totals.items():
        print(f"{category}: Rs. {total:.2f}")

    grand_total = sum(float(r["amount"]) for r in rows)

    biggest = max(rows, key=lambda r: float(r["amount"]))

    print(f"\nGrand Total: Rs. {grand_total:.2f}")
    print(
        f"Biggest Expense: {biggest['description']} "
        f"(Rs. {float(biggest['amount']):.2f})"
    )


def main():
    load_expenses()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses(load_expenses())

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            show_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
    