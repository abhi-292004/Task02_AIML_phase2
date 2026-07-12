import pandas as pd

from model.vectorizer import (
    load_students,
    load_jobs
)

from model.matcher import calculate_match
from model.threshold_validator import validate_threshold


students = load_students("data/students.csv")
jobs = load_jobs("data/jobs.csv")

results = []

for _, student in students.iterrows():

    for _, job in jobs.iterrows():

        score = calculate_match(student, job)

        eligible, reason = validate_threshold(student, job)

        results.append({

            "student_id": student["student_id"],
            "student_name": student["name"],

            "job_id": job["job_id"],
            "company": job["company"],

            "match_score": score,
            "eligible": eligible,
            "reason": reason

        })

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="match_score",
    ascending=False
)

results_df.to_csv(
    "outputs/match_results.csv",
    index=False
)

print(results_df.head(20))

print("\nResults Saved Successfully.")