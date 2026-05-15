from app.tools.jd_tools import extract_requirements, contains_skill
from app.tools.rag_tools import search_resumes


def parse_jd_node(state):
    jd = state["job_description"]

    if not jd.strip():
        state["reasoning_trace"].append("Job description is empty.")
    else:
        state["reasoning_trace"].append("Parsed job description successfully.")

    state["current_stage"] = "parse_jd"

    return state


def extract_requirements_node(state):
    requirements = extract_requirements(state["job_description"])

    state["extracted_requirements"] = requirements
    state["reasoning_trace"].append(
        "Extracted must-have skills, nice-to-have skills, and experience requirements."
    )
    state["current_stage"] = "extract_requirements"

    return state


def search_resumes_node(state):
    requirements = state["extracted_requirements"]

    query_parts = []
    query_parts.extend(requirements.get("must_have", []))
    query_parts.extend(requirements.get("nice_to_have", []))

    query = " ".join(query_parts)

    candidates = search_resumes(query)

    state["candidate_shortlist"] = candidates
    state["reasoning_trace"].append(
        f"Retrieved {len(candidates)} candidates from resume search."
    )
    state["current_stage"] = "search_resumes"

    return state


def rank_candidates_node(state):
    candidates = state["candidate_shortlist"]
    requirements = state["extracted_requirements"]

    ranked = []

    must_have = requirements.get("must_have", [])
    nice_to_have = requirements.get("nice_to_have", [])
    feedback = state.get("feedback", "").lower()

    bonus_skill = None

    if "aws" in feedback:
        bonus_skill = "aws"
    elif "react" in feedback:
        bonus_skill = "react"
    elif "docker" in feedback:
        bonus_skill = "docker"
    elif "typescript" in feedback:
        bonus_skill = "typescript"

    if bonus_skill:
        state["reasoning_trace"].append(
            f"Applied feedback: increased importance of {bonus_skill}."
        )

    for candidate in candidates:
        content = candidate["content"].lower()

        matched_must_have = [
    skill for skill in must_have
    if contains_skill(content, skill)
]

        matched_nice_to_have = [
    skill for skill in nice_to_have
    if contains_skill(content, skill)
]

        gaps = [
    skill for skill in must_have
    if not contains_skill(content, skill)
]

        score = candidate["score"]
        score += len(matched_must_have) * 10
        score += len(matched_nice_to_have) * 5

        if bonus_skill and contains_skill(content, bonus_skill):
            score += 10

        if not gaps:
            recommendation = "Strong Match"
        elif len(gaps) <= 2:
            recommendation = "Good Match"
        else:
            recommendation = "Weak Match"

        ranked.append({
            "candidate_id": candidate["candidate_id"],
            "score": score,
            "matched_skills": matched_must_have + matched_nice_to_have,
            "gaps": gaps,
            "strengths": matched_must_have + matched_nice_to_have,
            "recommendation": recommendation,
            "reason": f"Matched {len(matched_must_have)} must-have skills and {len(matched_nice_to_have)} nice-to-have skills."
        })

    ranked = sorted(ranked, key=lambda x: x["score"], reverse=True)

    state["ranking_results"] = ranked
    state["reasoning_trace"].append(
        "Ranked candidates using skill match, optional skills, and feedback criteria."
    )
    state["current_stage"] = "rank_candidates"

    return state


def generate_report_node(state):
    ranking_results = state["ranking_results"]

    report = "Candidate Matching Report\n"
    report += "=" * 30 + "\n\n"

    if not ranking_results:
        report += "No matching candidates found.\n"

    for index, candidate in enumerate(ranking_results, start=1):
        report += f"Rank {index}: {candidate['candidate_id']}\n"
        report += f"Score: {candidate['score']}\n"
        report += f"Recommendation: {candidate['recommendation']}\n"
        report += f"Matched Skills: {candidate['matched_skills']}\n"
        report += f"Gaps: {candidate['gaps']}\n"
        report += f"Reason: {candidate['reason']}\n"

        if candidate["gaps"]:
            report += f"Improvement Suggestion: Improve skills in {', '.join(candidate['gaps'])}\n"
        else:
            report += "Improvement Suggestion: Candidate strongly matches core requirements.\n"

        report += "\n"

    state["report"] = report
    state["reasoning_trace"].append(
        "Generated detailed candidate match report with strengths, gaps, and suggestions."
    )
    state["current_stage"] = "generate_report"

    return state


def human_feedback_node(state):
    feedback = state.get("feedback", "")

    if feedback:
        state["reasoning_trace"].append(
            f"Human feedback received: {feedback}"
        )
    else:
        state["reasoning_trace"].append(
            "No human feedback provided."
        )

    state["current_stage"] = "human_feedback"

    return state