
import json
import os
from datetime import datetime


DATABASE = "savings_data.json"


class SavingsTracker:

    def __init__(self):
        self.goals = self.load_data()

    def load_data(self):
        if not os.path.exists(DATABASE):
            return []

        try:
            with open(DATABASE, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Could not load saved data.")
            return []

    def save_data(self):
        with open(DATABASE, "w") as file:
            json.dump(self.goals, file, indent=4)

    def create_goal(self):
        name = input("Enter goal name: ").strip()

        if not name:
            print("Goal name cannot be empty!")
            return

        try:
            target = float(input("Enter target amount: ₹"))

            if target <= 0:
                print("Target must be greater than zero!")
                return

        except ValueError:
            print("Please enter a valid amount!")
            return

        goal = {
            "name": name,
            "target": target,
            "saved": 0,
            "created": datetime.now().strftime("%Y-%m-%d"),
            "history": []
        }

        self.goals.append(goal)
        self.save_data()

        print("Savings goal created successfully!")

    def deposit_money(self):
        self.show_goals()

        if not self.goals:
            return

        try:
            index = int(input("\nEnter goal number: ")) - 1

            if index < 0 or index >= len(self.goals):
                print("Invalid goal number!")
                return

            amount = float(input("Enter deposit amount: ₹"))

            if amount <= 0:
                print("Amount must be positive!")
                return

        except ValueError:
            print("Invalid input!")
            return

        goal = self.goals[index]

        goal["saved"] += amount

        goal["history"].append({
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

        self.save_data()

        print("Deposit successful!")
        print("Total saved: ₹", round(goal["saved"], 2))

        if goal["saved"] >= goal["target"]:
            print("Congratulations! Your goal is completed!")

    def show_goals(self):
        if not self.goals:
            print("\nNo savings goals found.")
            return

        print("\n========== YOUR SAVINGS GOALS ==========")

        for index, goal in enumerate(self.goals, start=1):
            target = goal["target"]
            saved = goal["saved"]

            percentage = min((saved / target) * 100, 100)
            remaining = max(target - saved, 0)

            print(f"\n{index}. {goal['name']}")
            print("Target: ₹", target)
            print("Saved: ₹", saved)
            print("Remaining: ₹", remaining)
            print("Progress:", round(percentage, 2), "%")

            if saved >= target:
                print("Status: COMPLETED")
            else:
                print("Status: IN PROGRESS")

    def show_history(self):
        self.show_goals()

        if not self.goals:
            return

        try:
            index = int(input("\nEnter goal number: ")) - 1

            if index < 0 or index >= len(self.goals):
                print("Invalid goal number!")
                return

        except ValueError:
            print("Invalid input!")
            return

        goal = self.goals[index]

        print("\n========== DEPOSIT HISTORY ==========")

        if not goal["history"]:
            print("No deposits made yet.")
            return

        for entry in goal["history"]:
            print(
                "Date:", entry["date"],
                "| Amount: ₹", entry["amount"]
            )

    def show_summary(self):
        if not self.goals:
            print("No savings data available.")
            return

        total_target = sum(
            goal["target"] for goal in self.goals
        )

        total_saved = sum(
            goal["saved"] for goal in self.goals
        )

        completed = sum(
            1 for goal in self.goals
            if goal["saved"] >= goal["target"]
        )

        print("\n========== SAVINGS SUMMARY ==========")
        print("Total Goals:", len(self.goals))
        print("Completed Goals:", completed)
        print("Total Target: ₹", round(total_target, 2))
        print("Total Saved: ₹", round(total_saved, 2))
        print(
            "Overall Progress:",
            round((total_saved / total_target) * 100, 2),
            "%"
        )

    def run(self):
        while True:
            print("\n======= SMART SAVINGS TRACKER =======")
            print("1. Create Savings Goal")
            print("2. Deposit Money")
            print("3. View All Goals")
            print("4. View Deposit History")
            print("5. View Savings Summary")
            print("6. Exit")

            choice = input("\nEnter choice: ").strip()

            if choice == "1":
                self.create_goal()

            elif choice == "2":
                self.deposit_money()

            elif choice == "3":
                self.show_goals()

            elif choice == "4":
                self.show_history()

            elif choice == "5":
                self.show_summary()

            elif choice == "6":
                print("Thank you for using Savings Tracker!")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":
    app = SavingsTracker()
    app.run()
