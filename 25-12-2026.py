
import os
from collections import Counter

def format_size(size):
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024

    return f"{size:.2f} PB"


def analyze_folder(folder_path):
    total_files = 0
    total_folders = 0
    total_size = 0

    file_types = Counter()
    largest_files = []

    for root, dirs, files in os.walk(folder_path):
        total_folders += len(dirs)

        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                size = os.path.getsize(file_path)

                total_files += 1
                total_size += size

                extension = os.path.splitext(filename)[1].lower()
                extension = extension if extension else "No Extension"

                file_types[extension] += 1

                largest_files.append((filename, size))

            except (PermissionError, OSError):
                continue

    largest_files.sort(key=lambda item: item[1], reverse=True)

    report = []
    report.append("FOLDER STORAGE ANALYSIS")
    report.append("=" * 35)
    report.append(f"Total Files: {total_files}")
    report.append(f"Total Folders: {total_folders}")
    report.append(f"Total Storage: {format_size(total_size)}")

    report.append("\nFILE TYPE ANALYSIS")
    report.append("-" * 35)

    for extension, count in file_types.most_common():
        report.append(f"{extension}: {count} files")

    report.append("\nTOP 5 LARGEST FILES")
    report.append("-" * 35)

    for filename, size in largest_files[:5]:
        report.append(f"{filename}: {format_size(size)}")

    return "\n".join(report)


def main():
    print("=== FOLDER STORAGE ANALYZER ===")

    folder_path = input("Enter folder path: ").strip().strip('"')

    if not os.path.isdir(folder_path):
        print("Invalid folder path!")
        return

    result = analyze_folder(folder_path)

    print("\n" + result)

    with open("storage_report.txt", "w", encoding="utf-8") as file:
        file.write(result)

    print("\nReport saved as storage_report.txt")


if __name__ == "__main__":
    main()
