
import json
import os
from datetime import datetime, date


class EventPlanner:

    def __init__(self):
        self.filename = "events.json"
        self.events = self.load_events()

    def load_events(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                return []
        return []

    def save_events(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.events, file, indent=4)

    def add_event(self):
        title = input("Event title: ").strip()
        description = input("Description: ").strip()
        event_date = input("Date (YYYY-MM-DD): ").strip()
        priority = input("Priority (High/Medium/Low): ").strip().capitalize()

        if not title or not description:
            print("Title and description are required!")
            return

        try:
            datetime.strptime(event_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return

        if priority not in ["High", "Medium", "Low"]:
            print("Invalid priority!")
            return

        event = {
            "id": max(
                (item["id"] for item in self.events),
                default=0
            ) + 1,
            "title": title,
            "description": description,
            "date": event_date,
            "priority": priority,
            "status": "Pending"
        }

        self.events.append(event)
        self.save_events()

        print("Event added successfully!")

    def view_events(self, event_list=None):
        if event_list is None:
            event_list = self.events

        if not event_list:
            print("No events found!")
            return

        print("\n===== EVENT LIST =====")

        for event in sorted(event_list, key=lambda x: x["date"]):
            print(f"\nID: {event['id']}")
            print(f"Title: {event['title']}")
            print(f"Description: {event['description']}")
            print(f"Date: {event['date']}")
            print(f"Priority: {event['priority']}")
            print(f"Status: {event['status']}")

    def search_event(self):
        keyword = input("Enter event title: ").lower()

        results = [
            event for event in self.events
            if keyword in event["title"].lower()
        ]

        self.view_events(results)

    def update_event(self):
        try:
            event_id = int(input("Enter event ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for event in self.events:
            if event["id"] == event_id:

                title = input("New title (Enter to skip): ").strip()
                description = input("New description (Enter to skip): ").strip()
                event_date = input("New date (Enter to skip): ").strip()
                priority = input("New priority (Enter to skip): ").strip().capitalize()

                if event_date:
                    try:
                        datetime.strptime(event_date, "%Y-%m-%d")
                    except ValueError:
                        print("Invalid date!")
                        return

                if priority and priority not in ["High", "Medium", "Low"]:
                    print("Invalid priority!")
                    return

                if title:
                    event["title"] = title

                if description:
                    event["description"] = description

                if event_date:
                    event["date"] = event_date

                if priority:
                    event["priority"] = priority

                self.save_events()
                print("Event updated successfully!")
                return

        print("Event not found!")

    def delete_event(self):
        try:
            event_id = int(input("Enter event ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for event in self.events:
            if event["id"] == event_id:
                self.events.remove(event)
                self.save_events()
                print("Event deleted successfully!")
                return

        print("Event not found!")

    def mark_completed(self):
        try:
            event_id = int(input("Enter event ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        for event in self.events:
            if event["id"] == event_id:
                event["status"] = "Completed"
                self.save_events()
                print("Event marked as completed!")
                return

        print("Event not found!")

    def show_upcoming(self):
        today = date.today()

        upcoming = [
            event for event in self.events
            if datetime.strptime(event["date"], "%Y-%m-%d").date() >= today
            and event["status"] == "Pending"
        ]

        self.view_events(upcoming)

    def show_statistics(self):
        total = len(self.events)

        completed = sum(
            1 for event in self.events
            if event["status"] == "Completed"
        )

        pending = total - completed

        print("\n===== EVENT STATISTICS =====")
        print("Total Events:", total)
        print("Completed Events:", completed)
        print("Pending Events:", pending)

    def menu(self):
        while True:
            print("\n===== SMART EVENT PLANNER =====")
            print("1. Add Event")
            print("2. View All Events")
            print("3. Search Event")
            print("4. Update Event")
            print("5. Delete Event")
            print("6. Mark Event Completed")
            print("7. Show Upcoming Events")
            print("8. Event Statistics")
            print("9. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_event()

            elif choice == "2":
                self.view_events()

            elif choice == "3":
                self.search_event()

            elif choice == "4":
                self.update_event()

            elif choice == "5":
                self.delete_event()

            elif choice == "6":
                self.mark_completed()

            elif choice == "7":
                self.show_upcoming()

            elif choice == "8":
                self.show_statistics()

            elif choice == "9":
                print("Events saved. Goodbye!")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":
    planner = EventPlanner()
    planner.menu()
