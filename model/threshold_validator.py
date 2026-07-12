SKILLS = [
    "python",
    "sql",
    "machine_learning",
    "communication"
]


def validate_threshold(student, job):
    """
    Returns:
        eligible(bool)
        reason(str)
    """

    failed = []

    for skill in SKILLS:

        if student[skill] < job[skill]:
            failed.append(skill)

    if len(failed) == 0:
        return True, "All thresholds satisfied."

    return False, "Missing threshold: " + ", ".join(failed)