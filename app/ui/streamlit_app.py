import streamlit as st

from app.agents.matching_agent import run_matching_agent
from app.tools.candidate_tools import (
    compare_candidates,
    generate_interview_questions,
    multi_round_screening,
    explain_ranking
)


st.set_page_config(
    page_title="Agentic Profile Matcher",
    layout="wide"
)

st.title("Agentic Profile Matching Assistant")

st.write(
    "This LangGraph-based agent matches job descriptions with resumes, "
    "ranks candidates, explains reasoning, supports feedback, and generates interview questions."
)

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


default_jd = """
We are looking for a Frontend Developer with React, JavaScript,
TypeScript and 3+ years of experience. AWS is nice to have.
"""


st.subheader("Job Description")

job_description = st.text_area(
    "Paste job description here",
    value=default_jd,
    height=180
)


st.subheader("Conversational Query")

user_query = st.text_input(
    "Ask the agent",
    placeholder="Example: Why did john_resume rank higher than rahul_resume?"
)

feedback = st.text_input(
    "Optional feedback / refinement",
    placeholder="Example: Prioritize AWS experience more"
)


def handle_query(query, job_description, feedback):
    query_lower = query.lower()

    if st.session_state.last_result is None:
        result = run_matching_agent(
            job_description=job_description,
            user_query=query,
            feedback=feedback
        )
        st.session_state.last_result = result
        return result["report"]

    ranking_results = st.session_state.last_result["ranking_results"]

    if "compare" in query_lower and "top" in query_lower:
        top_candidates = [
            candidate["candidate_id"]
            for candidate in ranking_results[:3]
        ]

        comparison = compare_candidates(top_candidates, ranking_results)
        return comparison

    if "why" in query_lower and "rank" in query_lower:
        candidate_names = []

        for candidate in ranking_results:
            candidate_id = candidate["candidate_id"].lower()
            if candidate_id in query_lower:
                candidate_names.append(candidate["candidate_id"])

        if len(candidate_names) >= 2:
            return explain_ranking(
                candidate_names[0],
                candidate_names[1],
                ranking_results
            )
        else:
            return "Please mention two candidate IDs, for example: Why did john_resume rank higher than rahul_resume?"

    if "interview" in query_lower and "question" in query_lower:
        for candidate in ranking_results:
            if candidate["candidate_id"].lower() in query_lower:
                return generate_interview_questions(candidate["candidate_id"])

        return "Please mention a candidate ID, for example: Generate interview questions for john_resume."

    if "screening" in query_lower or "hire" in query_lower:
        return multi_round_screening(ranking_results)

    if "prioritize" in query_lower or "more importance" in query_lower or feedback:
        result = run_matching_agent(
            job_description=job_description,
            user_query=query,
            feedback=query if query else feedback
        )
        st.session_state.last_result = result
        return result["report"]

    result = run_matching_agent(
        job_description=job_description,
        user_query=query,
        feedback=feedback
    )
    st.session_state.last_result = result
    return result["report"]


if st.button("Send Query"):
    if not job_description.strip():
        st.warning("Please enter a job description.")
    elif not user_query.strip():
        st.warning("Please enter a query.")
    else:
        response = handle_query(user_query, job_description, feedback)

        st.session_state.chat_history.append({
            "user": user_query,
            "agent": response
        })

        st.success("Agent response generated.")


st.divider()

if st.session_state.last_result:
    result = st.session_state.last_result

    st.subheader("Latest Candidate Matching Report")
    st.text(result["report"])

    st.subheader("Ranking Results")
    st.json(result["ranking_results"])

    st.subheader("Reasoning Trace")
    for step in result["reasoning_trace"]:
        st.write("-", step)


st.divider()

st.subheader("Conversation History")

if st.session_state.chat_history:
    for chat in st.session_state.chat_history:
        st.markdown(f"**User:** {chat['user']}")

        if isinstance(chat["agent"], dict):
            st.json(chat["agent"])
        else:
            st.text(chat["agent"])
else:
    st.info("No conversation yet.")