
from resume_parser import extract_resume_text

skills_list = [
    "Python",
    "Java",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "MS Excel",
    "MS Word",
    "Computer Typing",
    "Customer Handling",
    "Communication Skills",
    "Basic Accounting",
    "Problem Solving",
    "Time Management",
    "HTML",
    "CSS",
    "JavaScript"
]


def extract_skills(resume_text):

    found_skills = []

    resume_text = resume_text.lower()

    for skill in skills_list:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    return found_skills


if __name__ == "__main__":

    file_path = input("Enter Resume PDF Path: ")

    resume_text = extract_resume_text(file_path)

    skills = extract_skills(resume_text)

    print("\n========== DETECTED SKILLS ==========")

    for skill in skills:
        print("-", skill)

    print("Total Skills Found:", len(skills))
