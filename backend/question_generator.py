import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_question(parsed_resume):

    prompt = f"""
You are an experienced technical interviewer.

Analyze the candidate's resume information below and generate
6 relevant interview questions.

Resume information:

Name: {parsed_resume["name"]}
Education: {parsed_resume["education"]}
Skills: {parsed_resume["skills"]}
Experience: {parsed_resume["experience"]}
Projects: {parsed_resume["projects"]}

Rules:
1. Ask questions specifically related to the candidate's resume.
2. Focus mainly on technical skills and projects.
3. Include a mix of basic, intermediate and challenging questions.
4. Do not invent skills or experience that are not present.
5. Return ONLY the questions, one question per line.
6. Do not number the questions.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    questions = response.text.strip().split("\n")

    return questions