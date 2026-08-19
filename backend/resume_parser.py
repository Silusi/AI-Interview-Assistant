def parse_resume(resume_text):
    data = {
        "name": "",
        "education": "",
        "skills": "",
        "experience": "",
        "projects": ""
    }

    for line in resume_text.splitlines():
        line = line.strip()

        if line.startswith("Name:"):
            data["name"] = line.replace("Name:", "").strip()

        elif line.startswith("Education:"):
            data["education"] = line.replace("Education:", "").strip()

        elif line.startswith("Skills:"):
            data["skills"] = line.replace("Skills:", "").strip()

        elif line.startswith("Experience:"):
            data["experience"] = line.replace("Experience:", "").strip()

        elif line.startswith("Projects:"):
            data["projects"] = line.replace("Projects:", "").strip()

    return data
        