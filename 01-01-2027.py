
import json
import os
import csv
from collections import Counter


class FeedbackAnalyzer:

    def __init__(self):
        self.filename = "feedback_data.json"
        self.feedbacks = self.load_data()

        self.positive_words = {
            "good", "great", "excellent", "amazing",
            "helpful", "easy", "awesome", "love",
            "fast", "perfect", "nice", "best"
        }

        self.negative_words = {
            "bad", "poor", "slow", "terrible",
            "difficult", "worst", "hate", "broken",
            "expensive", "disappointing", "problem"
        }

    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                return []
        return []

    def save_data(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.feedbacks, file, indent=4)

    def classify_sentiment(self, message):
        words = {
            word.strip(".,!?;:").lower()
            for word in message.split()
        }

        positive_count = len(words & self.positive_words)
        negative_count = len(words & self.negative_words)

        if positive_count > negative_count:
            return "Positive"
        elif negative_count > positive_count:
            return "Negative"
        else:
            return "Neutral"

    def add_feedback(self):
        customer = input("Customer name: ").strip()
        message = input("Enter feedback: ").strip()

        if not customer or not message:
            print("Fields cannot be empty!")
            return

        try:
            rating = int(input("Enter rating (1-5): "))

            if rating < 1 or rating > 5:
                print("Rating must be between 1 and 5!")
                return

        except ValueError:
            print("Enter a valid rating!")
            return

        sentiment = self.classify_sentiment(message)

        feedback = {
            "id": max(
                (item["id"] for item in self.feedbacks),
                default=0
            ) + 1,
            "customer": customer,
            "message": message,
            "rating": rating,
            "sentiment": sentiment
        }

        self.feedbacks.append(feedback)
        self.save_data()

        print("\nFeedback added successfully!")
        print("Detected Sentiment:", sentiment)

    def view_feedback(self):
        if not self.feedbacks:
            print("No feedback available!")
            return

        print("\n===== CUSTOMER FEEDBACK =====")

        for item in self.feedbacks:
            print(f"\nID: {item['id']}")
            print("Customer:", item["customer"])
            print("Message:", item["message"])
            print("Rating:", item["rating"], "/ 5")
            print("Sentiment:", item["sentiment"])

    def search_feedback(self):
        keyword = input("Enter search keyword: ").lower()

        results = [
            item for item in self.feedbacks
            if keyword in item["message"].lower()
            or keyword in item["customer"].lower()
        ]

        if not results:
            print("No matching feedback found!")
            return

        for item in results:
            print(
                f"\n{item['customer']}: {item['message']}"
            )

    def show_statistics(self):
        if not self.feedbacks:
            print("No feedback available!")
            return

        ratings = [item["rating"] for item in self.feedbacks]

        sentiments = Counter(
            item["sentiment"] for item in self.feedbacks
        )

        print("\n===== FEEDBACK STATISTICS =====")
        print("Total Feedback:", len(self.feedbacks))
        print(f"Average Rating: {sum(ratings) / len(ratings):.2f}/5")

        print("\nSentiment Analysis:")

        for sentiment in ["Positive", "Negative", "Neutral"]:
            print(
                sentiment + ":",
                sentiments.get(sentiment, 0)
            )

        highest = max(self.feedbacks, key=lambda x: x["rating"])
        lowest = min(self.feedbacks, key=lambda x: x["rating"])

        print("\nHighest Rated Feedback:")
        print(highest["customer"], "-", highest["rating"], "/5")

        print("\nLowest Rated Feedback:")
        print(lowest["customer"], "-", lowest["rating"], "/5")

    def export_csv(self):
        if not self.feedbacks:
            print("Nothing to export!")
            return

        with open(
            "feedback_report.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fields = [
                "id", "customer", "message",
                "rating", "sentiment"
            ]

            writer = csv.DictWriter(
                file,
                fieldnames=fields
            )

            writer.writeheader()
            writer.writerows(self.feedbacks)

        print("CSV report exported successfully!")

    def menu(self):
        while True:
            print("\n===== SMART FEEDBACK ANALYZER =====")
            print("1. Add Feedback")
            print("2. View Feedback")
            print("3. Search Feedback")
            print("4. View Statistics")
            print("5. Export CSV")
            print("6. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_feedback()

            elif choice == "2":
                self.view_feedback()

            elif choice == "3":
                self.search_feedback()

            elif choice == "4":
                self.show_statistics()

            elif choice == "5":
                self.export_csv()

            elif choice == "6":
                print("Data saved. Goodbye!")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":
    app = FeedbackAnalyzer()
    app.menu()
