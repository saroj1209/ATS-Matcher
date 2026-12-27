
import json
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

def analyze_resume(resume_text, jd_text):

    prompt = f"""
    You are an expert ATS resume analyst and career advisor.

    Analyze the following resume against the job description.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {jd_text}

    Return ONLY valid JSON with this exact structure:

    {{
        "overall_feedback": "Detailed overall resume feedback",

        "matched_skills": [
            {{
                "skill": "Python",
                "status": "Matched",
                "resume_evidence": "Evidence from resume",
                "explanation": "Why it matches"
            }}
        ],

        "partial_skills": [
            {{
                "skill": "React",
                "status": "Partial",
                "resume_evidence": "Evidence from resume",
                "explanation": "What is missing or unclear"
            }}
        ],

        "missing_skills": [
            {{
                "skill": "Docker",
                "status": "Missing",
                "resume_evidence": "",
                "explanation": "Not demonstrated in the resume"
            }}
        ],

        "suggestions": [
            {{
                "section": "Projects",
                "issue": "Describe the identified issue",
                "recommendation": "Give a specific improvement"
            }}
        ]
    }}

    IMPORTANT RULES:

    1. Identify skills from the job description.
    2. Only mark skills as matched when resume evidence supports them.
    3. Mark skills as partial when evidence is weak or incomplete.
    4. Mark skills as missing when no evidence is found.
    5. Never invent experience, projects or qualifications.
    6. Give specific, actionable recommendations.
    7. Return valid JSON only, without Markdown formatting.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    return json.loads(response.text)
