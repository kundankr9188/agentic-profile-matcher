# Test Scenarios

This document contains conversation flows used to test the Agentic Profile Matching System.

---

## Scenario 1: Basic Candidate Search

### User Query

Find candidates with React and 3+ years experience

### Expected Behavior

The agent should:
- Parse the job description
- Extract React, JavaScript, TypeScript, AWS, and experience requirement
- Search resumes
- Rank candidates
- Generate a report

### Expected Output

John should rank higher than Rahul because John matches more required skills.

---

## Scenario 2: Compare Top Matches

### User Query

Compare the top 3 matches side by side

### Expected Behavior

The agent should:
- Select top-ranked candidates
- Compare scores, strengths, gaps, and matched skills

### Expected Output

A structured comparison of available top candidates.

---

## Scenario 3: Explain Ranking

### User Query

Why did john_resume rank higher than rahul_resume?

### Expected Behavior

The agent should:
- Compare both candidates
- Explain score difference
- Show matched skills and gaps

### Expected Output

John ranks higher because he matches React, JavaScript, TypeScript, and AWS, while Rahul only matches React and JavaScript.

---

## Scenario 4: Iterative Refinement

### User Query

Prioritize AWS experience more

### Expected Behavior

The agent should:
- Update ranking criteria
- Re-run candidate ranking
- Explain that AWS was given more importance

### Expected Output

Candidates with AWS experience should receive a score boost.

---

## Scenario 5: Interview Question Generation

### User Query

Generate interview questions for john_resume

### Expected Behavior

The agent should:
- Identify the candidate
- Generate screening questions

### Expected Output

A list of technical and behavioral interview questions.

---

## Scenario 6: Multi-Round Screening

### User Query

Run final screening and give hire recommendations

### Expected Behavior

The agent should:
- Perform initial screening
- Perform second-round analysis
- Generate final hire/no-hire recommendation

### Expected Output

Top candidates should receive recommendations such as Strong Hire, Hire, Borderline, or No Hire.