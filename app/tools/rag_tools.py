from app.tools.file_tools import load_resumes


def search_resumes(query: str, resume_folder: str = "app/data/resumes"):
    resumes = load_resumes(resume_folder)

    results = []

    query_words = query.lower().split()

    for resume in resumes:
        content = resume["content"].lower()

        score = 0

        for word in query_words:
            if word in content:
                score += 1

        if score > 0:
            results.append({
                "candidate_id": resume["candidate_id"],
                "content": resume["content"],
                "score": score
            })

    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return results[:10]