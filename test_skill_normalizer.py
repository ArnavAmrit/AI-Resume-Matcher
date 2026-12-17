
from services.skill_normalizer import normalize_skill, expand_skill

test_skills = [
    "Python programming",
    "Java programming",
    "Perl programming",
    "C/C++ programming",
    "DSA",
    "Computer science fundamentals (object-oriented design, operating systems, algorithms, data structures, complexity analysis)"
]

for skill in test_skills:
    print(f"\nOriginal: {skill}")
    print("Expanded:", expand_skill(skill))
