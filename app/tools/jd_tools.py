import re


def contains_skill(text: str, skill: str) -> bool:
    text = text.lower()
    skill = skill.lower()

    escaped_skill = re.escape(skill)

    pattern = r"(?<![a-zA-Z0-9])" + escaped_skill + r"(?![a-zA-Z0-9])"

    return re.search(pattern, text) is not None


def extract_requirements(jd: str):
    jd_lower = jd.lower()

    must_have = []
    nice_to_have = []

    common_skills = [
        "spring boot",
        "machine learning",
        "node.js",
        "typescript",
        "javascript",
        "kubernetes",
        "python",
        "java",
        "react",
        "sql",
        "aws",
        "docker",
        "fastapi",
        "flask",
        "mongodb"
    ]

    for skill in common_skills:
        if contains_skill(jd_lower, skill):
            must_have.append(skill)

    if "nice to have" in jd_lower or "preferred" in jd_lower:
        for skill in common_skills:
            if contains_skill(jd_lower, skill) and skill not in must_have:
                nice_to_have.append(skill)

    experience = "Not specified"

    if "3+" in jd_lower or "3 years" in jd_lower:
        experience = "3+ years"
    elif "5+" in jd_lower or "5 years" in jd_lower:
        experience = "5+ years"

    return {
        "must_have": must_have,
        "nice_to_have": nice_to_have,
        "experience": experience
    }