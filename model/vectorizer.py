import pandas as pd

SKILLS = [
    "python",
    "sql",
    "machine_learning",
    "communication"
]


def load_students(path):
    """
    Load student dataset
    """
    return pd.read_csv(path)


def load_jobs(path):
    """
    Load job dataset
    """
    return pd.read_csv(path)


def get_student_vectors(df):
    """
    Return student feature vectors
    """
    return df[SKILLS]


def get_job_vectors(df):
    """
    Return job feature vectors
    """
    return df[SKILLS]