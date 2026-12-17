import re
import unicodedata
SKILL_ALIASES = {
    # Data structures and algorithms
    "dsa": "data structures and algorithms",
    "data structure and algorithm": "data structures and algorithms",
    "data structures & algorithms": "data structures and algorithms",

    # Operating systems
    "os": "operating systems",
    "operating system": "operating systems",

    # Object-oriented programming
    "oop": "object-oriented programming",
    "oops": "object-oriented programming",
    "object oriented programming": "object-oriented programming",
    "object-oriented programming": "object-oriented programming",

    # JavaScript
    "js": "javascript",
}


def normalize_skill(skill: str) -> str:
    """
    Normalize a skill name into a consistent representation.
    """
    normalized = unicodedata.normalize("NFKC", skill)
    normalized = normalized.casefold().strip()

    # Standardize hyphen variants
    normalized = re.sub(r"[\u2010-\u2015\u2212]", "-", normalized)

    # Standardize whitespace
    normalized = " ".join(normalized.split())

    return SKILL_ALIASES.get(normalized, normalized)


def expand_skill(skill: str) -> list[str]:
    """
    Expand compound skills and requirements into atomic skills.
    """
    normalized = normalize_skill(skill)

    # Computer science fundamentals
    if "computer science fundamentals" in normalized:
        return [
            "object-oriented design",
            "operating systems",
            "algorithms",
            "data structures",
            "complexity analysis"
        ]

    # Data structures and algorithms
    if normalized == "data structures and algorithms":
        return ["data structures", "algorithms"]

    # C/C++ means either C or C++
    if normalized == "c/c++" or normalized == "c/c++ programming":
        return ["c", "c++"]

    # Programming language descriptions
    language_patterns = {
        "python programming": "python",
        "java programming": "java",
        "perl programming": "perl",
    }

    if normalized in language_patterns:
        return [language_patterns[normalized]]

    return [normalized]
