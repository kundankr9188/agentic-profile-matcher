# State Machine Diagram

This diagram represents the LangGraph workflow used in the Agentic Profile Matching System.

```mermaid
graph TD
    A[START] --> B[Parse Job Description]
    B --> C[Extract Requirements]
    C --> D[Search Resumes using RAG/File Tools]
    D --> E[Rank Candidates]
    E --> F[Generate Match Report]
    F --> G[Human Feedback Loop]
    G --> H{Need Re-ranking?}
    H -->|Yes| C
    H -->|No| I[END]