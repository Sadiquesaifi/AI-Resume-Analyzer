
import json
from pathlib import Path

from resume_parser import extract_resume_text
from skills_extractor import extract_skills

BASE_DIR = Path(__file__).parent
JOBS_FILE = BASE_DIR / "dataset" / "jobs.json"


def load_jobs():
    with open(JOBS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def calculate_match(candidate_skills, required_skills):

    candidate_skills_lower = [
        skill.lower() for skill in candidate_skills
    ]

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in candidate_skills_lower
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in candidate_skills_lower
    ]

    if not required_skills:
        percentage = 0
    else:
        percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

    return matched_skills, missing_skills, percentage


def analyze_resume(resume_path):

    resume_text = extract_resume_text(resume_path)
    candidate_skills = extract_skills(resume_text)
    jobs = load_jobs()

    results = []

    for job in jobs:

        matched, missing, percentage = calculate_match(
            candidate_skills,
            job["required_skills"]
        )

        results.append({
            "job_title": job["job_title"],
            "company": job["company"],
            "percentage": round(percentage, 2),
            "matched_skills": matched,
            "missing_skills": missing
        })

    results.sort(
        key=lambda item: item["percentage"],
        reverse=True
    )

    return candidate_skills, results


if __name__ == "__main__":

    resume_path = input("Enter Resume PDF Path: ")

    candidate_skills, results = analyze_resume(resume_path)

    print("\n========== AI JOB MATCHING REPORT ==========")

    print("\nCandidate Skills:")

    for skill in candidate_skills:
        print("-", skill)

    print("\n========== JOB RECOMMENDATIONS ==========")

    for job in results:

        print("\nJob Title:", job["job_title"])
        print("Company:", job["company"])
        print("Match Percentage:", job["percentage"], "%")
        print("Matched Skills:", job["matched_skills"])
        print("Missing Skills:", job["missing_skills"])
