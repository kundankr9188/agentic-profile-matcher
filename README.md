# Agentic Profile Matching System

## Overview

Agentic Profile Matching System is a LangGraph-based AI agent that matches job descriptions with candidate resumes. It extracts requirements, searches resumes, ranks candidates, explains reasoning, supports iterative refinement, and generates interview questions.

This project demonstrates an agentic workflow for recruitment and candidate screening.

---

## Assignment Requirements Covered

### Part A: Agent Architecture

- Implemented `matching_agent.py` using LangGraph
- Designed agent state to track:
  - conversation history
  - current query
  - job description
  - extracted requirements
  - candidate shortlist
  - ranking results
  - reasoning trace
  - human feedback
- Implemented graph workflow:

```text
START → Parse JD → Extract Requirements → Search Resumes → Rank Candidates → Generate Report → Human Feedback Loop → END