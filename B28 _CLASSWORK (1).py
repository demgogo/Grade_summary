# ============================================================
#  CLASSWORK: grade_summary  &  student_card
# CLASS ID: B28
# ============================================================


def grade_summary(*args, subject="General"):
    """
    Summarise a collection of numeric scores for a given subject.

    Parameters
    ----------
    *args    : int or float
        Any number of scores passed as positional arguments.
    subject  : str, optional
        Name of the subject (default: "General").

    Returns
    -------
    str
        A formatted summary string, or "No scores provided." when
        no scores are supplied.
    """
    if not args:
        return "No scores provided."

    # --- find highest & lowest without max() / min() ---
    highest = args[0]
    lowest  = args[0]

    for score in args:
        if score > highest:
            highest = score
        if score < lowest:
            lowest = score

    total   = 0
    for score in args:
        total += score

    count   = len(args)
    average = round(total / count, 1)

    return (
        f"Subject: {subject} | "
        f"Scores: {count} | "
        f"Highest: {highest} | "
        f"Lowest: {lowest} | "
        f"Average: {average}"
    )


# ------------------------------------------------------------


def student_card(name, cohort, **kwargs):
    """
    Print a neatly formatted student identity card.

    Parameters
    ----------
    name   : str
        Full name of the student.
    cohort : int or str
        Cohort number / label.
    **kwargs : str
        Any extra fields to display, e.g. track, level, email.
    """
    # Merge the fixed fields with the extra ones so everything
    # passes through the same printing loop.
    fields = {"Name": name, "Cohort": cohort, **kwargs}

    for label, value in fields.items():
        # ljust(12) ensures every label column is exactly 12 chars wide
        print(f"{label.ljust(12)}: {value}")


# ============================================================
#  Tests
# ============================================================

if __name__ == "__main__":

    print("=" * 55)
    print("  grade_summary  —  tests")
    print("=" * 55)

    # Test 1 – explicit subject
    print(grade_summary(92, 85, 76, 60, 88, subject="Mathematics"))

    # Test 2 – default subject
    print(grade_summary(70, 55, 90, 45, 78, 63))

    # Test 3 – single score
    print(grade_summary(88, subject="Physics"))

    # Test 4 – no scores provided
    print(grade_summary(subject="Chemistry"))

    print()
    print("=" * 55)
    print("  student_card  —  tests")
    print("=" * 55)

    # Test 1
    print("\n--- Card 1 ---")
    student_card(
        "Ada Okafor",
        3,
        track="Data Engineering",
        level="Intermediate",
    )

    # Test 2 – with email
    print("\n--- Card 2 ---")
    student_card(
        "Chidi Nwosu",
        5,
        track="Backend Development",
        level="Advanced",
        email="chidi@example.com",
    )

    # Test 3 – minimal card
    print("\n--- Card 3 ---")
    student_card("Fatima Bello", 1)
