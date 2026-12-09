
import json
import random
import os

DATABASE = "flashcards.json"


def load_flashcards():
    if not os.path.exists(DATABASE):
        return []

    try:
        with open(DATABASE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not load flashcards.")
        return []


def save_flashcards(cards):
    with open(DATABASE, "w", encoding="utf-8") as file:
        json.dump(cards, file, indent=4)


def add_flashcard():
    cards = load_flashcards()

    question = input("Enter question: ").strip()
    answer = input("Enter answer: ").strip()
    topic = input("Enter topic: ").strip()

    if not question or not answer or not topic:
        print("All fields are required!")
        return

    card = {
        "question": question,
        "answer": answer,
        "topic": topic,
        "attempts": 0,
        "correct": 0
    }

    cards.append(card)
    save_flashcards(cards)

    print("Flashcard added successfully!")


def view_flashcards():
    cards = load_flashcards()

    if not cards:
        print("No flashcards available.")
        return

    print("\n========== YOUR FLASHCARDS ==========")

    for index, card in enumerate(cards, start=1):
        print(f"\n{index}. {card['question']}")
        print("Topic:", card["topic"])
        print("Answer:", card["answer"])


def start_quiz():
    cards = load_flashcards()

    if not cards:
        print("Please add flashcards first!")
        return

    quiz_cards = random.sample(cards, min(5, len(cards)))

    score = 0
    wrong_topics = []

    print("\n========== QUIZ STARTED ==========")

    for index, card in enumerate(quiz_cards, start=1):
        print(f"\nQuestion {index}:")
        print(card["question"])

        user_answer = input("Your answer: ").strip()

        card["attempts"] += 1

        if user_answer.casefold() == card["answer"].casefold():
            print("Correct answer!")
            card["correct"] += 1
            score += 1
        else:
            print("Incorrect!")
            print("Correct Answer:", card["answer"])
            wrong_topics.append(card["topic"])

    save_flashcards(cards)

    accuracy = (score / len(quiz_cards)) * 100

    print("\n========== QUIZ RESULT ==========")
    print("Total Questions:", len(quiz_cards))
    print("Correct Answers:", score)
    print("Wrong Answers:", len(quiz_cards) - score)
    print("Accuracy:", round(accuracy, 2), "%")

    if wrong_topics:
        print("\nTopics to revise:")
        for topic in sorted(set(wrong_topics)):
            print("-", topic)


def show_performance():
    cards = load_flashcards()

    if not cards:
        print("No performance data available.")
        return

    total_attempts = sum(card["attempts"] for card in cards)
    total_correct = sum(card["correct"] for card in cards)

    print("\n========== LEARNING PERFORMANCE ==========")
    print("Total Flashcards:", len(cards))
    print("Total Attempts:", total_attempts)
    print("Correct Answers:", total_correct)

    if total_attempts > 0:
        accuracy = (total_correct / total_attempts) * 100
        print("Overall Accuracy:", round(accuracy, 2), "%")
    else:
        print("No quiz attempts yet.")

    print("\nTopic-wise Performance:")

    topics = {}

    for card in cards:
        topic = card["topic"]

        if topic not in topics:
            topics[topic] = {"attempts": 0, "correct": 0}

        topics[topic]["attempts"] += card["attempts"]
        topics[topic]["correct"] += card["correct"]

    for topic, data in topics.items():
        if data["attempts"] > 0:
            accuracy = (
                data["correct"] / data["attempts"]
            ) * 100
            print(topic, ":", round(accuracy, 2), "%")
        else:
            print(topic, ": Not attempted")


def main():
    while True:
        print("\n======= SMART FLASHCARD SYSTEM =======")
        print("1. Add Flashcard")
        print("2. View Flashcards")
        print("3. Start Quiz")
        print("4. View Performance")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_flashcard()

        elif choice == "2":
            view_flashcards()

        elif choice == "3":
            start_quiz()

        elif choice == "4":
            show_performance()

        elif choice == "5":
            print("Keep learning! Goodbye.")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
