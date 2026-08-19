from resume_reader import read_resume
from resume_parser import parse_resume
from question_generator import generate_question


resume = read_resume("data/sample_resume.txt")

if resume:
    parsed_resume = parse_resume(resume)

    print("\n--- PARSED RESUME ---")
    print("Name:", parsed_resume["name"])
    print("Education:", parsed_resume["education"])
    print("Skills:", parsed_resume["skills"])
    print("Experience:", parsed_resume["experience"])
    print("Projects:", parsed_resume["projects"])

questions = generate_question(parsed_resume)

print("\n--- INTERVIEW QUESTIONS ---")

for question in questions:
    print(question)
