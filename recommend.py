"""
recommend.py
Recommendation v1 — content-based matching between student skills and job requirements.

Approach:
1. Treat each student's skills and each job's required_skills as a text "document".
2. Vectorize all documents with TF-IDF.
3. For a given student, compute cosine similarity against every job.
4. Return the top-N highest scoring jobs.

This is intentionally simple (v1). It can be swapped later for embeddings,
collaborative filtering, or a hybrid model without changing the API surface.
"""

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

STUDENTS_PATH = "data/students.csv"
JOBS_PATH = "data/jobs.csv"


def load_data():
    students = pd.read_csv(STUDENTS_PATH)
    jobs = pd.read_csv(JOBS_PATH)
    return students, jobs


def recommend_jobs_for_student(student_id: str, top_n: int = 3):
    students, jobs = load_data()

    student_row = students[students["student_id"] == student_id]
    if student_row.empty:
        return {"error": f"student_id '{student_id}' not found"}

    student_skills = student_row.iloc[0]["skills"]

    # Combine student's skill string with all job skill strings into one corpus
    corpus = [student_skills] + jobs["required_skills"].tolist()

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus)

    # First row = student vector, remaining rows = job vectors
    student_vector = tfidf_matrix[0:1]
    job_vectors = tfidf_matrix[1:]

    scores = cosine_similarity(student_vector, job_vectors).flatten()

    jobs = jobs.copy()
    jobs["match_score"] = scores
    top_matches = jobs.sort_values("match_score", ascending=False).head(top_n)

    return {
        "student_id": student_id,
        "student_name": student_row.iloc[0]["name"],
        "student_skills": student_skills,
        "recommendations": [
            {
                "job_id": row["job_id"],
                "company": row["company"],
                "role": row["role"],
                "match_score": round(float(row["match_score"]), 3),
            }
            for _, row in top_matches.iterrows()
        ],
    }


if __name__ == "__main__":
    # Quick manual test when run directly: python recommend.py
    result = recommend_jobs_for_student("S001", top_n=3)
    import json
    print(json.dumps(result, indent=2))
