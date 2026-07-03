from flask import Flask, render_template, request, send_file

from src.resume_reader import read_resume
from src.skill_analyser import (
    find_skills,
    calculate_score,
    find_missing_skills,
    get_suggestion,
    ats_score
)
from src.report_generator import generate_report

from src.job_roles import roles

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])

def analyze():

    job_role = request.form.get("job_role")

    required_skills = roles[job_role]

    print(request.form)

    file = request.files["resume"]

    resume = read_resume(file)

    found_skills = find_skills(resume)

    matched_skills = []

    for skill in required_skills:
        if skill in found_skills:
            matched_skills.append(skill)

    match_percentage = round((len(matched_skills) / len(required_skills)) * 100)

    score = calculate_score(found_skills, required_skills)

    missing_skills = find_missing_skills(found_skills)

    suggestion = get_suggestion(score)

    ats = ats_score(resume)

    generate_report(found_skills, score, missing_skills)

    if score >= 80:
        score_color = "#28a745"
    elif score >= 50:
        score_color = "#ff9800"
    else:
        score_color = "#dc3545"

    return render_template(
        "result.html",
        score=score,
        found_skills=found_skills,
        missing_skills=missing_skills,
        suggestion=suggestion,
        score_color=score_color,
        ats=ats,
        job_role=job_role,
        required_skills=required_skills,
        matched_skills=matched_skills,
        match_percentage=match_percentage
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)