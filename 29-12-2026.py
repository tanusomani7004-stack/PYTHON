
import json
import os


class ReadingTracker:

    def __init__(self, filename="reading_data.json"):
        self.filename = filename
        self.books = self.load_data()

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
            json.dump(self.books, file, indent=4)

    def add_book(self):
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()

        if not title or not author:
            print("Title and author cannot be empty!")
            return

        book = {
            "id": len(self.books) + 1,
            "title": title,
            "author": author,
            "total_pages": 0,
            "pages_read": 0,
            "status": "Not Started"
        }

        try:
            total_pages = int(input("Enter total pages: "))

            if total_pages <= 0:
                print("Pages must be greater than zero!")
                return

            book["total_pages"] = total_pages

        except ValueError:
            print("Please enter a valid number!")
            return

        self.books.append(book)
        self.save_data()

        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books found!")
            return

        print("\n===== YOUR BOOKS =====")

        for book in self.books:
            print(f"\nID: {book['id']}")
            print(f"Title: {book['title']}")
            print(f"Author: {book['author']}")
            print(
                f"Progress: {book['pages_read']}/"
                f"{book['total_pages']} pages"
            )
            print(f"Status: {book['status']}")

    def update_progress(self):
        try:
            book_id = int(input("Enter book ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for book in self.books:
            if book["id"] == book_id:

                try:
                    pages = int(input("Enter pages read so far: "))

                    if pages < 0 or pages > book["total_pages"]:
                        print("Invalid page count!")
                        return

                    book["pages_read"] = pages

                    if pages == 0:
                        book["status"] = "Not Started"
                    elif pages == book["total_pages"]:
                        book["status"] = "Completed"
                    else:
                        book["status"] = "Reading"

                    self.save_data()
                    print("Progress updated successfully!")
                    return

                except ValueError:
                    print("Enter a valid number!")
                    return

        print("Book not found!")

    def search_book(self):
        keyword = input("Enter book title to search: ").lower()

        matches = [
            book for book in self.books
            if keyword in book["title"].lower()
        ]

        if not matches:
            print("No matching books found!")
            return

        for book in matches:
            print(f"\n{book['title']} by {book['author']}")
            print("Status:", book["status"])

    def show_statistics(self):
        total = len(self.books)

        completed = sum(
            1 for book in self.books
            if book["status"] == "Completed"
        )

        reading = sum(
            1 for book in self.books
            if book["status"] == "Reading"
        )

        not_started = total - completed - reading

        total_pages = sum(
            book["total_pages"] for book in self.books
        )

        pages_read = sum(
            book["pages_read"] for book in self.books
        )

        print("\n===== READING STATISTICS =====")
        print("Total Books:", total)
        print("Completed:", completed)
        print("Currently Reading:", reading)
        print("Not Started:", not_started)
        print("Total Pages:", total_pages)
        print("Pages Read:", pages_read)

        if total_pages > 0:
            percentage = (pages_read / total_pages) * 100
            print(f"Overall Progress: {percentage:.2f}%")

    def menu(self):
        while True:
            print("\n===== PERSONAL READING TRACKER =====")
            print("1. Add Book")
            print("2. View Books")
            print("3. Update Reading Progress")
            print("4. Search Book")
            print("5. Reading Statistics")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_book()

            elif choice == "2":
                self.view_books()

            elif choice == "3":
                self.update_progress()

            elif choice == "4":
                self.search_book()

            elif choice == "5":
                self.show_statistics()

            elif choice == "6":
                print("Your reading data is saved. Goodbye!")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    tracker = ReadingTracker()
    tracker.menu()
