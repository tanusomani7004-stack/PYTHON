
import json
import os
import csv


class InternshipTracker:

    def __init__(self):
        self.filename = "internships.json"
        self.applications = self.load_data()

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
            json.dump(self.applications, file, indent=4)

    def add_application(self):
        company = input("Company name: ").strip()
        role = input("Job role: ").strip()
        location = input("Location: ").strip()
        date = input("Application date (YYYY-MM-DD): ").strip()

        if not company or not role or not date:
            print("Required fields cannot be empty!")
            return

        from datetime import datetime

        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format!")
            return

        application = {
            "id": max(
                (item["id"] for item in self.applications),
                default=0
            ) + 1,
            "company": company,
            "role": role,
            "location": location,
            "date": date,
            "status": "Applied"
        }

        self.applications.append(application)
        self.save_data()

        print("Application added successfully!")

    def view_applications(self, records=None):
        if records is None:
            records = self.applications

        if not records:
            print("No applications found!")
            return

        print("\n===== INTERNSHIP APPLICATIONS =====")

        for item in records:
            print(f"\nID: {item['id']}")
            print("Company:", item["company"])
            print("Role:", item["role"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Status:", item["status"])

    def update_status(self):
        try:
            app_id = int(input("Enter application ID: "))
        except ValueError:
            print("Invalid ID!")
            return

        valid_statuses = [
            "Applied",
            "Shortlisted",
            "Interview",
            "Selected",
            "Rejected"
        ]

        for item in self.applications:
            if item["id"] == app_id:

                print("\nAvailable statuses:")
                for status in valid_statuses:
                    print("-", status)

                new_status = input("Enter new status: ").strip().capitalize()

                if new_status not in valid_statuses:
                    print("Invalid status!")
                    return

                item["status"] = new_status
                self.save_data()

                print("Status updated successfully!")
                return

        print("Application not found!")

    def search_application(self):
        keyword = input("Search company or role: ").lower()

        results = [
            item for item in self.applications
            if keyword in item["company"].lower()
            or keyword in item["role"].lower()
        ]

        self.view_applications(results)

    def filter_status(self):
        status = input("Enter status: ").strip().capitalize()

        results = [
            item for item in self.applications
            if item["status"] == status
        ]

        self.view_applications(results)

    def show_statistics(self):
        if not self.applications:
            print("No application data available!")
            return

        print("\n===== APPLICATION STATISTICS =====")
        print("Total Applications:", len(self.applications))

        statuses = [
            "Applied",
            "Shortlisted",
            "Interview",
            "Selected",
            "Rejected"
        ]

        for status in statuses:
            count = sum(
                1 for item in self.applications
                if item["status"] == status
            )

            print(f"{status}: {count}")

    def export_csv(self):
        if not self.applications:
            print("No records to export!")
            return

        with open(
            "internship_report.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            fields = [
                "id", "company", "role",
                "location", "date", "status"
            ]

            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(self.applications)

        print("CSV report exported successfully!")

    def menu(self):
        while True:
            print("\n===== INTERNSHIP TRACKER =====")
            print("1. Add Application")
            print("2. View Applications")
            print("3. Update Status")
            print("4. Search Application")
            print("5. Filter by Status")
            print("6. View Statistics")
            print("7. Export CSV")
            print("8. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_application()

            elif choice == "2":
                self.view_applications()

            elif choice == "3":
                self.update_status()

            elif choice == "4":
                self.search_application()

            elif choice == "5":
                self.filter_status()

            elif choice == "6":
                self.show_statistics()

            elif choice == "7":
                self.export_csv()

            elif choice == "8":
                print("Application data saved. Goodbye!")
                break

            else:
                print("Invalid choice!")


if __name__ == "__main__":
    tracker = InternshipTracker()
    tracker.menu()
