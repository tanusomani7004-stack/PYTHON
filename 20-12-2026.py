
import json
import os
from datetime import datetime
from collections import defaultdict

DATABASE = "expenses.json"


class BillManager:

    def __init__(self):
        self.expenses = self.load_data()

    def load_data(self):
        if not os.path.exists(DATABASE):
            return []

        try:
            with open(DATABASE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Unable to load expense data.")
            return []

    def save_data(self):
        with open(DATABASE, "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self):
        print("\n========== ADD EXPENSE ==========")

        title = input("Enter expense title: ").strip()
        category = input("Enter category: ").strip()

        if not title or not category:
            print("Title and category are required!")
            return

        try:
            amount = float(input("Enter amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero!")
                return

        except ValueError:
            print("Please enter a valid amount!")
            return

        expense = {
            "id": len(self.expenses) + 1,
            "title": title,
            "category": category,
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        self.expenses.append(expense)
        self.save_data()

        print("Expense added successfully!")

    def view_expenses(self):
        print("\n========== EXPENSE HISTORY ==========")

        if not self.expenses:
            print("No expenses recorded.")
            return

        for expense in self.expenses:
            print(
                f"\nID: {expense['id']}"
                f"\nTitle: {expense['title']}"
                f"\nCategory: {expense['category']}"
                f"\nAmount: ₹{expense['amount']}"
                f"\nDate: {expense['date']}"
            )

    def category_analysis(self):
        print("\n========== CATEGORY ANALYSIS ==========")

        if not self.expenses:
            print("No expense data available.")
            return

        category_totals = defaultdict(float)

        for expense in self.expenses:
            category_totals[expense["category"]] += expense["amount"]

        for category, total in category_totals.items():
            print(category, ":", "₹", round(total, 2))

    def monthly_analysis(self):
        print("\n========== MONTHLY ANALYSIS ==========")

        if not self.expenses:
            print("No expense data available.")
            return

        monthly_totals = defaultdict(float)

        for expense in self.expenses:
            month = expense["date"][:7]
            monthly_totals[month] += expense["amount"]

        for month, total in sorted(monthly_totals.items()):
            print(month, ":", "₹", round(total, 2))

    def highest_expense(self):
        print("\n========== HIGHEST EXPENSE ==========")

        if not self.expenses:
            print("No expenses available.")
            return

        highest = max(
            self.expenses,
            key=lambda expense: expense["amount"]
        )

        print("Title:", highest["title"])
        print("Category:", highest["category"])
        print("Amount: ₹", highest["amount"])
        print("Date:", highest["date"])

    def total_expenses(self):
        total = sum(
            expense["amount"] for expense in self.expenses
        )

        print("\nTotal Expenses: ₹", round(total, 2))

    def run(self):
        while True:
            print("\n======= SMART BILL MANAGER =======")
            print("1. Add Expense")
            print("2. View Expense History")
            print("3. Category-wise Analysis")
            print("4. Monthly Analysis")
            print("5. Highest Expense")
            print("6. Total Expenses")
            print("7. Exit")

            choice = input("\nEnter your choice: ").strip()

            if choice == "1":
                self.add_expense()

            elif choice == "2":
                self.view_expenses()

            elif choice == "3":
                self.category_analysis()

            elif choice == "4":
                self.monthly_analysis()

            elif choice == "5":
                self.highest_expense()

            elif choice == "6":
                self.total_expenses()

            elif choice == "7":
                print("Thank you for using Smart Bill Manager!")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    app = BillManager()
    app.run()
