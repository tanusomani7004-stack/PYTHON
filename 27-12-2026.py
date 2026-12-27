
import os
import hashlib
from difflib import SequenceMatcher
from itertools import combinations


class DuplicateDetector:

    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.files = {}
        self.duplicates = []
        self.similar_files = []

    def load_files(self):
        for filename in os.listdir(self.folder_path):

            file_path = os.path.join(self.folder_path, filename)

            if os.path.isfile(file_path) and filename.endswith(".txt"):
                try:
                    with open(file_path, "r", encoding="utf-8") as file:
                        self.files[filename] = file.read()

                except (OSError, UnicodeDecodeError):
                    print("Could not read:", filename)

        print("Total files loaded:", len(self.files))

    def calculate_hash(self, content):
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    def find_duplicates(self):
        hash_map = {}

        for filename, content in self.files.items():
            file_hash = self.calculate_hash(content)

            if file_hash in hash_map:
                hash_map[file_hash].append(filename)
            else:
                hash_map[file_hash] = [filename]

        for group in hash_map.values():
            if len(group) > 1:
                self.duplicates.append(group)

    def find_similar_files(self):
        for file1, file2 in combinations(self.files.keys(), 2):

            content1 = self.files[file1]
            content2 = self.files[file2]

            similarity = SequenceMatcher(
                None, content1, content2
            ).ratio() * 100

            if 70 <= similarity < 100:
                self.similar_files.append(
                    (file1, file2, similarity)
                )

    def display_report(self):
        print("\n===== DUPLICATE REPORT =====")

        if self.duplicates:
            print("\nExact Duplicate Files:")

            for group in self.duplicates:
                print(", ".join(group))
        else:
            print("\nNo exact duplicates found.")

        if self.similar_files:
            print("\nSimilar Files:")

            for file1, file2, score in self.similar_files:
                print(
                    f"{file1} <-> {file2}: {score:.2f}%"
                )
        else:
            print("\nNo similar files found.")

    def save_report(self):
        with open("duplicate_report.txt", "w", encoding="utf-8") as file:

            file.write("DUPLICATE CONTENT REPORT\n")
            file.write("=" * 35 + "\n")

            for group in self.duplicates:
                file.write("Exact Duplicates: " + ", ".join(group) + "\n")

            for file1, file2, score in self.similar_files:
                file.write(
                    f"Similar: {file1}, {file2} - {score:.2f}%\n"
                )

        print("\nReport saved successfully!")


def main():
    print("===== DUPLICATE CONTENT DETECTOR =====")

    folder = input("Enter folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("Invalid folder path!")
        return

    detector = DuplicateDetector(folder)

    detector.load_files()
    detector.find_duplicates()
    detector.find_similar_files()
    detector.display_report()
    detector.save_report()


if __name__ == "__main__":
    main()
