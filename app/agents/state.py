from typing import TypedDict, List, Dict, Any


class AgentState(TypedDict):
    conversation_history: List[str]
    current_query: str
    job_description: str
    extracted_requirements: Dict[str, Any]
    candidate_shortlist: List[Dict[str, Any]]
    ranking_results: List[Dict[str, Any]]
    report: str
    feedback: str
    reasoning_trace: List[str]
    current_stage: str