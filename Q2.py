
# Question 2


def subjects_of(student: str) -> set:
    """All subjects `student` takes."""
    return {subject for subject, roster in grades.items() if student in roster}


def takes_all(grades: dict) -> set:
    """Students enrolled in every subject, via set intersection."""
    subject_rosters = [set(roster.keys()) for roster in grades.values()]
    if not subject_rosters:
        return set()
    result = subject_rosters[0]
    for roster in subject_rosters[1:]:
        result &= roster
    return result


def student_average(grades: dict, student: str) -> float:
    """Average grade across the student's subjects, rounded to 2 decimals."""
    scores = [roster[student] for roster in grades.values() if student in roster]
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 2)


def honor_roll(grades: dict, limit: float = 1.5) -> list:
    """Alphabetically sorted list of students whose average is <= limit."""
    all_students = {s for roster in grades.values() for s in roster}
    return sorted(s for s in all_students if student_average(grades, s) <= limit)



# Demo

grades = {
    "math": {"anna": 1.7, "ben": 2.3, "clara": 1.0},
    "physics": {"ben": 3.0, "clara": 1.3, "david": 2.0},
    "art": {"anna": 1.0, "david": 1.7},
}

if __name__ == "__main__":
    print("Subjects of anna:", subjects_of("anna"))
    print("Subjects of ben:", subjects_of("ben"))
    print("Subjects of nobody:", subjects_of("nobody"))

    print("Students taking all subjects:", takes_all(grades))

    print("Average anna:", student_average(grades, "anna"))
    print("Average ben:", student_average(grades, "ben"))
    print("Average of unknown student:", student_average(grades, "eve"))

    print("Honor roll (<=1.5):", honor_roll(grades))
    print("Honor roll (<=2.0):", honor_roll(grades, limit=2.0))