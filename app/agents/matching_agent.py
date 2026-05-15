from app.agents.graph import build_matching_graph


def run_matching_agent(job_description: str, user_query: str = "", feedback: str = ""):
    app = build_matching_graph()

    initial_state = {
        "conversation_history": [],
        "current_query": user_query,
        "job_description": job_description,
        "extracted_requirements": {},
        "candidate_shortlist": [],
        "ranking_results": [],
        "report": "",
        "feedback": feedback,
        "reasoning_trace": [],
        "current_stage": "start"
    }

    final_state = app.invoke(initial_state)

    return final_state


if __name__ == "__main__":
    jd = """
    We are looking for a Frontend Developer with React, JavaScript,
    TypeScript and 3+ years of experience. AWS is nice to have.
    """

    result = run_matching_agent(jd)

    print(result["report"])

    print("\nReasoning Trace:")
    for step in result["reasoning_trace"]:
        print("-", step)