
import re
import os

SKILLS = {
    "python", "java", "javascript", "c++", "sql",
    "html", "css", "react", "node.js", "mongodb",
    "mysql", "machine learning", "deep learning",
    "artificial intelligence", "data analysis",
    "pandas", "numpy", "scikit-learn",
    "tensorflow", "pytorch", "git", "github",
    "docker", "aws", "azure", "communication",
    "problem solving", "teamwork", "leadership",
    "flask", "django", "fastapi", "rest api"
}


def read_resume():
    path = input("Enter resume text file path: ").strip().strip('"')

    if not os.path.isfile(path):
        print("Resume file not found!")
        return None

    try:
        with open(path, "r", encoding="utf-8") as file:
            return file.read().lower()

    except (OSError, UnicodeDecodeError):
        print("Unable to read resume!")
        return None


def extract_skills(text):
    found_skills = set()

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.add(skill)

    return found_skills


def analyze_resume(resume, job_description):
    resume_skills = extract_skills(resume)
    required_skills = extract_skills(job_description)

    matched = resume_skills.intersection(required_skills)
    missing = required_skills.difference(resume_skills)

    if required_skills:
        score = (len(matched) / len(required_skills)) * 100
    else:
        score = 0

    return resume_skills, matched, missing, score


def show_results(resume_skills, matched, missing, score):
    print("\n========== RESUME ANALYSIS ==========")

    print("\nSkills Found in Resume:")

    if resume_skills:
        for skill in sorted(resume_skills):
            print("-", skill)
    else:
        print("No recognized skills found.")

    print("\nMatching Skills:")

    for skill in sorted(matched):
        print("+", skill)

    print("\nMissing Skills:")

    if missing:
        for skill in sorted(missing):
            print("-", skill)
    else:
        print("No missing skills detected!")

    print("\nResume Match Score:", round(score, 2), "%")

    print("\n========== SUGGESTIONS ==========")

    if score >= 80:
        print("Your resume has strong skill overlap with this job.")
    elif score >= 50:
        print("Consider highlighting relevant experience and projects.")
    else:
        print("Review the job requirements and relevant skills.")

    if missing:
        print("Review these missing skills and learn them if relevant.")
        print("Only include skills you genuinely possess.")


def save_report(resume_skills, matched, missing, score):
    with open("resume_report.txt", "w", encoding="utf-8") as file:
        file.write("SMART RESUME ANALYZER REPORT\n")
        file.write("============================\n\n")

        file.write(f"Match Score: {score:.2f}%\n\n")

        file.write("Resume Skills:\n")
        file.write(", ".join(sorted(resume_skills)) + "\n\n")

        file.write("Matching Skills:\n")
        file.write(", ".join(sorted(matched)) + "\n\n")

        file.write("Missing Skills:\n")
        file.write(", ".join(sorted(missing)) + "\n")

    print("\nReport saved as resume_report.txt")


def main():
    print("======= SMART RESUME ANALYZER =======")

    resume = read_resume()

    if resume is None:
        return

    print("\nPaste the job description below.")
    print("Enter END on a new line when finished.")

    job_lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        job_lines.append(line)

    job_description = "\n".join(job_lines).lower()

    if not job_description.strip():
        print("Job description cannot be empty!")
        return

    resume_skills, matched, missing, score = analyze_resume(
        resume, job_description
    )

    show_results(resume_skills, matched, missing, score)

    save_report(resume_skills, matched, missing, score)


if __name__ == "__main__":
    main()
