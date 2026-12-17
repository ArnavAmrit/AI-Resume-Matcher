
import json
import os

from dotenv import load_dotenv
from groq import Groq

from services.skill_normalizer import expand_skill
from models.job import JobD
from models.resume import Resume
from models.match import MatchResult
from config import MODEL_NAME, TEMPERATURE


# Load environment variables
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY not found.")

client = Groq(api_key=my_api_key)


def final_score(job: JobD, resume: Resume) -> MatchResult:

    # Get the JSON schema for the expected LLM response
    match_schema = MatchResult.model_json_schema()

    # ----------------------------------------
    # 1. Normalize and expand job requirements
    # ----------------------------------------

    normalized_job_skills = set()

    for skill in job.required_skills + job.preferred_skills:
        normalized_job_skills.update(expand_skill(skill))

    # ----------------------------------------
    # 2. Normalize and expand resume skills
    # ----------------------------------------

    normalized_resume_skills = set()

    for skill in resume.skills:
        normalized_resume_skills.update(expand_skill(skill))

    # ----------------------------------------
    # 3. Find exact skill matches
    # ----------------------------------------

    matching_skills = normalized_job_skills.intersection(
        normalized_resume_skills
    )

    # Temporary debugging output
    print("\nNormalized job skills:")
    print(sorted(normalized_job_skills))

    print("\nNormalized resume skills:")
    print(sorted(normalized_resume_skills))

    print("\nNormalized matching skills:")
    print(sorted(matching_skills))

    # ----------------------------------------
    # 4. Prepare the LLM prompt
    # ----------------------------------------

    prompt = f"""
You are an experienced technical recruiter.

Compare the candidate's resume against the job description.

JOB DESCRIPTION:
{job.model_dump_json(indent=2)}

CANDIDATE RESUME:
{resume.model_dump_json(indent=2)}

Return a JSON object matching this schema:

{match_schema}

EVALUATION INSTRUCTIONS:

1. Identify the candidate's name.
2. Calculate an overall match score between 0 and 100.
3. List skills that match the job requirements.
4. List missing required skills separately from missing preferred skills.
5. Determine whether the candidate meets the minimum experience requirement.
6. Determine whether the candidate meets the education requirement.
7. Provide a concise verdict explaining the overall suitability.

IMPORTANT:

- Base your evaluation only on the supplied resume and job description.
- Do not assume a candidate has a skill or qualification unless there is evidence.
- Do not treat missing information as proof that a candidate lacks a qualification.
- If experience or education cannot be determined, use null.
- Do not invent candidate details.
- Return valid JSON only.
"""

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response_format = {
        "type": "json_object"
    }

    # ----------------------------------------
    # 5. Call the Groq API
    # ----------------------------------------

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        response_format=response_format,
        temperature=TEMPERATURE
    )

    # ----------------------------------------
    # 6. Parse and validate the response
    # ----------------------------------------

    data = json.loads(response.choices[0].message.content)

    return MatchResult(**data)
