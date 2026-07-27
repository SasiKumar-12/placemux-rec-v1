# PlaceMux — Recommendation v1

A content-based recommendation engine that matches students to job postings based on skill overlap, with a live dashboard to explore matches.

Built for **PlaceMux · AI/ML Engineer · Task 17 (Week 5, Phase 2)** — "Ship recommendation v1."

## What it does

- Compares a student's skills against every job posting's required skills using **TF-IDF + cosine similarity**.
- Returns the top-N best-matching jobs for any student, with a match score (0–1).
- Exposes this as a **Flask API** and a simple **browser dashboard**.

## Project structure

```
placemux-rec-v1/
├── app.py              # Flask API + dashboard route
├── recommend.py         # Core recommendation logic (TF-IDF + cosine similarity)
├── dashboard.html        # Browser UI — pick a student, see ranked matches
├── requirements.txt      # Python dependencies
└── data/
    ├── students.csv      # Mock student profiles (id, name, skills)
    └── jobs.csv          # Mock job postings (id, company, role, required_skills)
```

## Setup

1. Clone the repo and move into it:
   ```
   git clone <your-repo-url>
   cd placemux-rec-v1
   ```

2. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # Mac/Linux
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Run it

Start the server:
```
python app.py
```

- API health check: `http://127.0.0.1:5000/`
- Full student list: `http://127.0.0.1:5000/students`
- Recommendations for a student: `http://127.0.0.1:5000/recommend/S001`
- Dashboard (UI): `http://127.0.0.1:5000/dashboard`

## API reference

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Health check |
| `/students` | GET | List all students |
| `/recommend/<student_id>` | GET | Top job matches for a student. Optional `?top_n=N` (default 3) |
| `/dashboard` | GET | Interactive browser UI |

## Notes / next steps (v2 ideas)

- Swap mock CSVs in `data/` for real student and job data.
- Replace TF-IDF with embeddings for more nuanced skill matching.
- Add feedback loop (accepted/rejected recommendations) to improve ranking over time.