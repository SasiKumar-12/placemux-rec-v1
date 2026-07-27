"""
app.py
Recommendation v1 — Flask API

Endpoints:
  GET /                          -> health check
  GET /recommend/<student_id>    -> top job recommendations for a student
  GET /students                  -> list all students (for demo/testing)
"""

from flask import Flask, jsonify, request, send_from_directory
from recommend import recommend_jobs_for_student, load_data

app = Flask(__name__)


@app.route("/")
def health():
    return jsonify({"status": "ok", "service": "PlaceMux Recommendation v1"})


@app.route("/dashboard")
def dashboard():
    return send_from_directory(".", "dashboard.html")


@app.route("/students")
def list_students():
    students, _ = load_data()
    return jsonify(students.to_dict(orient="records"))


@app.route("/recommend/<student_id>")
def recommend(student_id):
    top_n = request.args.get("top_n", default=3, type=int)
    result = recommend_jobs_for_student(student_id, top_n=top_n)
    if "error" in result:
        return jsonify(result), 404
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
