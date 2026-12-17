from pathlib import Path
import time

from services.extractor import extract_text
from services.job_parser import parse_job_description
from services.resume_parser import parse_resume
from services.matcher import final_score

# Get job description from JD folder
jd_folder = Path("JD")

jd_files = [
    file for file in jd_folder.iterdir()
    if file.is_file() and file.suffix.lower() in [".pdf", ".docx"]
]

if len(jd_files) == 0:
    raise FileNotFoundError("No PDF or DOCX job description found in JD folder.")

if len(jd_files) > 1:
    raise ValueError("Please keep only one job description in the JD folder.")

jd_file_path = jd_files[0]

# Extract job description text
job_description_text = extract_text(jd_file_path).strip()

if not job_description_text:
    raise ValueError("The job description document contains no extractable text.")

print(f"\nSuccessfully extracted JD: {jd_file_path.name}")

# Parse job description once
job = parse_job_description(job_description_text)

print("\n========== EXTRACTED JOB DATA ==========")
print(job.model_dump())

resume_folder = Path("resumes")
all_results = []

for file_path in resume_folder.iterdir():

    # Skip unsupported files
    if file_path.suffix.lower() not in [".pdf", ".docx"]:
        continue

    print(f"\nProcessing: {file_path.name}")

    # Step 1: Extract resume text
    resume_text = extract_text(file_path)

    # Step 2: Parse resume
    resume = parse_resume(resume_text)

    print("\n========== EXTRACTED RESUME DATA ==========")
    print("Skills:", resume.skills)
    print("Experience:", resume.experiences)
    print("Education:", resume.education)

    # Optional: Avoid API rate limits
    time.sleep(5)

    # Step 3: Match resume with job
    match = final_score(job, resume)

    # Optional: Avoid API rate limits
    time.sleep(5)

    print(f"Score: {match.score}%")

    all_results.append({
        "name": match.candidate_name,
        "score": match.score,
        "matching_skills": match.matching_skills,
        "missing_required_skills": match.missing_required_skills,
        "missing_preferred_skills": match.missing_preferred_skills,
        "experience_requirement_met": match.experience_requirement_met,
        "education_requirement_met": match.education_requirement_met,
        "verdict": match.verdict
    })


# Sort candidates by score
all_results.sort(
    key=lambda candidate: candidate["score"],
    reverse=True
)

top_2 = all_results[:2]
lowest_2 = all_results[-2:]


print("\n========== TOP 2 CANDIDATES ==========")

for candidate in top_2:
    print(f"\n{candidate['name']} - {candidate['score']}%")
    print({
    "matching_skills": candidate["matching_skills"],
    "missing_required_skills": candidate["missing_required_skills"],
    "missing_preferred_skills": candidate["missing_preferred_skills"],
    "experience_requirement_met": candidate["experience_requirement_met"],
    "education_requirement_met": candidate["education_requirement_met"],
    "verdict": candidate["verdict"]
})


print("\n========== LOWEST 2 CANDIDATES ==========")

for candidate in lowest_2:
    print(f"\n{candidate['name']} - {candidate['score']}%")
    print({
    "matching_skills": candidate["matching_skills"],
    "missing_required_skills": candidate["missing_required_skills"],
    "missing_preferred_skills": candidate["missing_preferred_skills"],
    "experience_requirement_met": candidate["experience_requirement_met"],
    "education_requirement_met": candidate["education_requirement_met"],
    "verdict": candidate["verdict"]
})