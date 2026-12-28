
import os
import ast


class CodeAnalyzer:

    def __init__(self, folder_path):
        self.folder_path = folder_path
        self.results = []

    def analyze_file(self, file_path):
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                code = file.read()

            lines = code.splitlines()

            total_lines = len(lines)
            blank_lines = 0
            comment_lines = 0
            todo_comments = []

            for number, line in enumerate(lines, start=1):
                stripped = line.strip()

                if not stripped:
                    blank_lines += 1

                elif stripped.startswith("#"):
                    comment_lines += 1

                if "TODO" in stripped:
                    todo_comments.append(
                        f"Line {number}: {stripped}"
                    )

            try:
                tree = ast.parse(code)

                functions = [
                    node.name for node in ast.walk(tree)
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                ]

                classes = [
                    node.name for node in ast.walk(tree)
                    if isinstance(node, ast.ClassDef)
                ]

                imports = set()

                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        for name in node.names:
                            imports.add(name.name)

                    elif isinstance(node, ast.ImportFrom):
                        if node.module:
                            imports.add(node.module)

            except SyntaxError:
                functions = []
                classes = []
                imports = set()

            code_lines = total_lines - blank_lines - comment_lines

            return {
                "filename": os.path.basename(file_path),
                "total_lines": total_lines,
                "blank_lines": blank_lines,
                "comment_lines": comment_lines,
                "code_lines": code_lines,
                "functions": functions,
                "classes": classes,
                "imports": sorted(imports),
                "todos": todo_comments
            }

        except (OSError, UnicodeDecodeError):
            print("Could not read:", file_path)
            return None

    def scan_folder(self):
        for root, dirs, files in os.walk(self.folder_path):
            for filename in files:

                if filename.endswith(".py"):
                    path = os.path.join(root, filename)

                    result = self.analyze_file(path)

                    if result:
                        self.results.append(result)

    def display_report(self):
        print("\n===== CODE STATISTICS REPORT =====")

        total_files = len(self.results)
        total_lines = sum(r["total_lines"] for r in self.results)
        total_code = sum(r["code_lines"] for r in self.results)

        print("Python Files:", total_files)
        print("Total Lines:", total_lines)
        print("Code Lines:", total_code)

        for result in self.results:
            print("\nFile:", result["filename"])
            print("Total Lines:", result["total_lines"])
            print("Blank Lines:", result["blank_lines"])
            print("Comment Lines:", result["comment_lines"])
            print("Code Lines:", result["code_lines"])

            print("Functions:", result["functions"])
            print("Classes:", result["classes"])
            print("Imports:", result["imports"])

            print("TODOs:")
            for todo in result["todos"]:
                print(" -", todo)

    def save_report(self):
        with open("code_statistics_report.txt", "w", encoding="utf-8") as file:

            file.write("PYTHON CODE STATISTICS REPORT\n")
            file.write("=" * 40 + "\n")

            for result in self.results:
                file.write(f"\nFile: {result['filename']}\n")
                file.write(f"Total Lines: {result['total_lines']}\n")
                file.write(f"Code Lines: {result['code_lines']}\n")
                file.write(f"Functions: {result['functions']}\n")
                file.write(f"Classes: {result['classes']}\n")
                file.write(f"Imports: {result['imports']}\n")
                file.write(f"TODOs: {result['todos']}\n")

        print("\nReport saved successfully!")


def main():
    print("===== SMART CODE ANALYZER =====")

    folder = input("Enter project folder path: ").strip().strip('"')

    if not os.path.isdir(folder):
        print("Invalid folder path!")
        return

    analyzer = CodeAnalyzer(folder)

    analyzer.scan_folder()
    analyzer.display_report()
    analyzer.save_report()


if __name__ == "__main__":
    main()
