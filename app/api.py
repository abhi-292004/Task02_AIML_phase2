from fastapi import FastAPI, HTTPException
import pandas as pd

from model.matcher import calculate_match
from model.threshold_validator import validate_threshold

app = FastAPI(title="PlaceMux Job Matching API")

students = pd.read_csv("data/students.csv")
jobs = pd.read_csv("data/jobs.csv")


@app.get("/")
def home():
    return {"message": "PlaceMux Job Matching API is Running"}


@app.get("/students")
def get_students():
    return students.to_dict(orient="records")


@app.get("/jobs")
def get_jobs():
    return jobs.to_dict(orient="records")


@app.get("/match/{student_id}/{job_id}")
def match_student(student_id: int, job_id: int):

    student = students[students["student_id"] == student_id]
    job = jobs[jobs["job_id"] == job_id]

    if student.empty:
        raise HTTPException(status_code=404, detail="Student Not Found")

    if job.empty:
        raise HTTPException(status_code=404, detail="Job Not Found")

    student = student.iloc[0]
    job = job.iloc[0]

    score = calculate_match(student, job)

    eligible, reason = validate_threshold(student, job)

    return {
        "student": student["name"],
        "company": job["company"],
        "match_score": score,
        "eligible": eligible,
        "reason": reason
    }