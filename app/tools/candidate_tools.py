def compare_candidates(candidate_ids: list, ranking_results: list):
    selected = [
        candidate for candidate in ranking_results
        if candidate["candidate_id"] in candidate_ids
    ]

    comparison = {}

    for candidate in selected:
        comparison[candidate["candidate_id"]] = {
            "score": candidate.get("score", 0),
            "strengths": candidate.get("strengths", []),
            "gaps": candidate.get("gaps", []),
            "matched_skills": candidate.get("matched_skills", []),
            "recommendation": candidate.get("recommendation", ""),
            "reason": candidate.get("reason", "")
        }

    return comparison


def generate_interview_questions(candidate_id: str):
    return {
        "candidate_id": candidate_id,
        "questions": [
            "Can you explain your most relevant project for this role?",
            "Which technologies have you used in production?",
            "How do you handle debugging and performance issues?",
            "Describe a challenging technical problem you solved.",
            "Why do you think you are suitable for this position?"
        ]
    }


def multi_round_screening(ranking_results: list):
    initial_screen = ranking_results[:10]
    second_round = initial_screen[:5]
    final_round = second_round[:3]

    recommendations = []

    for candidate in final_round:
        score = candidate.get("score", 0)

        if score >= 40:
            decision = "Strong Hire"
        elif score >= 25:
            decision = "Hire"
        elif score >= 10:
            decision = "Borderline"
        else:
            decision = "No Hire"

        recommendations.append({
            "candidate_id": candidate["candidate_id"],
            "decision": decision,
            "score": score,
            "reason": candidate.get("reason", ""),
            "strengths": candidate.get("strengths", []),
            "gaps": candidate.get("gaps", [])
        })

    return {
        "initial_screen_top_10": initial_screen,
        "second_round_top_5": second_round,
        "final_recommendations": recommendations
    }


def explain_ranking(candidate_a: str, candidate_b: str, ranking_results: list):
    candidate_a_data = None
    candidate_b_data = None

    for candidate in ranking_results:
        if candidate["candidate_id"].lower() == candidate_a.lower():
            candidate_a_data = candidate

        if candidate["candidate_id"].lower() == candidate_b.lower():
            candidate_b_data = candidate

    if not candidate_a_data or not candidate_b_data:
        return {
            "error": "One or both candidates were not found in ranking results."
        }

    if candidate_a_data["score"] >= candidate_b_data["score"]:
        higher = candidate_a_data
        lower = candidate_b_data
    else:
        higher = candidate_b_data
        lower = candidate_a_data

    return {
        "higher_ranked_candidate": higher["candidate_id"],
        "lower_ranked_candidate": lower["candidate_id"],
        "higher_score": higher["score"],
        "lower_score": lower["score"],
        "reason": (
            f"{higher['candidate_id']} ranked higher because they matched "
            f"{len(higher.get('matched_skills', []))} skills: {higher.get('matched_skills', [])}, "
            f"while {lower['candidate_id']} matched "
            f"{len(lower.get('matched_skills', []))} skills: {lower.get('matched_skills', [])}."
        ),
        "higher_candidate_strengths": higher.get("strengths", []),
        "lower_candidate_strengths": lower.get("strengths", []),
        "higher_candidate_gaps": higher.get("gaps", []),
        "lower_candidate_gaps": lower.get("gaps", [])
    }