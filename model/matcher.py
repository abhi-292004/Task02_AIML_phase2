from sklearn.metrics.pairwise import cosine_similarity

SKILLS = [
    "python",
    "sql",
    "machine_learning",
    "communication"
]

def calculate_match(student, job):
    student_vector = student[SKILLS].values.reshape(1, -1)
    job_vector = job[SKILLS].values.reshape(1, -1)

    score = cosine_similarity(student_vector, job_vector)[0][0]

    return round(score * 100, 2)