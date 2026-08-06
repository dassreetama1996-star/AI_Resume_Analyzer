import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Create the Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_resume(resume_text, job_role):
    prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the following resume for the job role: {job_role}.

Provide:

## ATS Score
## Strengths
## Weaknesses
## Missing Skills
## Grammar Suggestions
## Improved Professional Summary

Resume:
{resume_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_tokens=1200
    )

    return response.choices[0].message.content