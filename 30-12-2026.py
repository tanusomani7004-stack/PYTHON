
import json
import os
import csv


class BookmarkManager:

    def __init__(self):
        self.filename = "bookmarks.json"
        self.bookmarks = self.load_data()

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
            json.dump(self.bookmarks, file, indent=4)

    def add_bookmark(self):
        title = input("Website name: ").strip()
        url = input("Website URL: ").strip()
        category = input("Category: ").strip()

        if not title or not url or not category:
            print("All fields are required!")
            return

        if not url.startswith(("http://", "https://")):
            print("Enter a valid URL starting with http:// or https://")
            return

        bookmark = {
            "id": max(
                (item["id"] for item in self.bookmarks),
                default=0
            ) + 1,
            "title": title,
            "url": url,
            "category": category
        }

        self.bookmarks.append(bookmark)
        self.save_data()

        print("Bookmark added successfully!")

    def view_bookmarks(self):
        if not self.bookmarks:
            print("No bookmarks available!")
            return

        print("\n===== ALL BOOKMARKS =====")

        for item in self.bookmarks:
            print(f"\nID: {item['id']}")
            print(f"Title: {item['title']}")
            print(f"URL: {item['url']}")
            print(f"Category: {item['category']}")

    def search_bookmark(self):
        keyword = input("Enter title or category: ").lower()

        results = [
            item for item in self.bookmarks
            if keyword in item["title"].lower()
            or keyword in item["category"].lower()
        ]

        if not results:
            print("No matching bookmarks found!")
            return

        for item in results:
            print(f"\n{item['title']} - {item['url']}")
            print("Category:", item["category"])

    def update_bookmark(self):
        try:
            bookmark_id = int(input("Enter bookmark ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for item in self.bookmarks:
            if item["id"] == bookmark_id:
                title = input("New title (Enter to skip): ").strip()
                url = input("New URL (Enter to skip): ").strip()
                category = input("New category (Enter to skip): ").strip()

                if url and not url.startswith(("http://", "https://")):
                    print("Invalid URL!")
                    return

                if title:
                    item["title"] = title

                if url:
                    item["url"] = url

                if category:
                    item["category"] = category

                self.save_data()
                print("Bookmark updated successfully!")
                return

        print("Bookmark not found!")

    def delete_bookmark(self):
        try:
            bookmark_id = int(input("Enter bookmark ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for item in self.bookmarks:
            if item["id"] == bookmark_id:
                self.bookmarks.remove(item)
                self.save_data()
                print("Bookmark deleted successfully!")
                return

        print("Bookmark not found!")

    def category_statistics(self):
        categories = {}

        for item in self.bookmarks:
            category = item["category"]
            categories[category] = categories.get(category, 0) + 1

        print("\n===== CATEGORY STATISTICS =====")

        if not categories:
            print("No categories available!")
            return

        for category, count in categories.items():
            print(f"{category}: {count} bookmarks")

    def export_csv(self):
        if not self.bookmarks:
            print("No bookmarks to export!")
            return

        with open("bookmarks_export.csv", "w", newline="", encoding="utf-8") as file:
            fields = ["id", "title", "url", "category"]

            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(self.bookmarks)

        print("Bookmarks exported to bookmarks_export.csv!")

    def menu(self):
        while True:
            print("\n===== SMART BOOKMARK MANAGER =====")
            print("1. Add Bookmark")
            print("2. View Bookmarks")
            print("3. Search Bookmark")
            print("4. Update Bookmark")
            print("5. Delete Bookmark")
            print("6. Category Statistics")
            print("7. Export CSV")
            print("8. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_bookmark()

            elif choice == "2":
                self.view_bookmarks()

            elif choice == "3":
                self.search_bookmark()

            elif choice == "4":
                self.update_bookmark()

            elif choice == "5":
                self.delete_bookmark()

            elif choice == "6":
                self.category_statistics()

            elif choice == "7":
                self.export_csv()

            elif choice == "8":
                print("Bookmarks saved. Goodbye!")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":
    manager = BookmarkManager()
    manager.menu()
