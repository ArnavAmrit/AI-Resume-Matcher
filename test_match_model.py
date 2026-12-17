from models.match import MatchResult

result = MatchResult(
    candidate_name="Arnav Amrit",
    score=78,
    matching_skills=["Python", "Java"],
    missing_required_skills=["Operating Systems"],
    missing_preferred_skills=["Distributed Systems"],
    experience_requirement_met=True,
    education_requirement_met=True,
    verdict="Strong technical foundation."
)

print(result.model_dump())