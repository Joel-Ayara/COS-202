"""
PERSONAL POCKET CGPA CALCULATOR (PPC)
--------------------------------------
A lightweight, menu-driven console tool that lets a student compute their
Semester GPA and cumulative CGPA anywhere, anytime — no need to queue up at
AVERS. Built entirely around Python's selection control statements
(if / elif / else) to convert raw scores into grade points, classify
academic standing, and drive the menu logic.

Grading scale used (standard 5-point Nigerian university system):
    70 - 100  -> A  -> 5 points
    60 - 69   -> B  -> 4 points
    50 - 59   -> C  -> 3 points
    45 - 49   -> D  -> 2 points
    40 - 44   -> E  -> 1 point
    0  - 39   -> F  -> 0 points
"""


def score_to_grade_point(score):
    """Convert a numeric score (0-100) to a (letter_grade, grade_point) pair
    using selection control statements."""
    if score < 0 or score > 100:
        return None, None
    elif score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    else:
        return "F", 0


def classify_cgpa(cgpa):
    """Classify a CGPA into a degree class using selection control statements."""
    if cgpa >= 4.50:
        return "First Class"
    elif cgpa >= 3.50:
        return "Second Class Upper (2:1)"
    elif cgpa >= 2.50:
        return "Second Class Lower (2:2)"
    elif cgpa >= 1.50:
        return "Third Class"
    elif cgpa >= 1.00:
        return "Pass"
    else:
        return "Fail / Withdrawal Risk"


def get_positive_int(prompt):
    """Repeatedly prompt until the user supplies a valid positive integer."""
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) > 0:
            return int(value)
        print("  Please enter a whole number greater than 0.")


def get_valid_score(prompt):
    """Repeatedly prompt until the user supplies a valid score between 0-100."""
    while True:
        value = input(prompt).strip()
        try:
            score = float(value)
        except ValueError:
            print("  Please enter a numeric score.")
            continue

        if score < 0 or score > 100:
            print("  Score must be between 0 and 100.")
        else:
            return score


def enter_semester():
    """Collect course data for one semester and return (quality_points, units, gpa)."""
    num_courses = get_positive_int("How many courses this semester? ")

    total_units = 0
    total_quality_points = 0
    print("\n  Enter details for each course:")

    for i in range(1, num_courses + 1):
        print(f"\n  Course {i}:")
        code = input("    Course code (e.g. COS 202): ").strip().upper() or f"COURSE{i}"
        units = get_positive_int("    Credit units: ")
        score = get_valid_score("    Score (0-100): ")

        grade, point = score_to_grade_point(score)
        quality_points = point * units

        total_units += units
        total_quality_points += quality_points

        print(f"    -> {code}: {units} unit(s), Score {score:.1f}, "
              f"Grade {grade} ({point} pts), Quality Points = {quality_points}")

    gpa = total_quality_points / total_units if total_units else 0
    print(f"\n  SEMESTER SUMMARY: Total Units = {total_units}, "
          f"Total Quality Points = {total_quality_points}, GPA = {gpa:.2f}")

    return total_quality_points, total_units, gpa


def show_summary(cumulative_quality_points, cumulative_units, semester_count):
    """Display the running CGPA summary using selection control for classification."""
    print("\n" + "=" * 45)
    print("            PPC — CUMULATIVE SUMMARY")
    print("=" * 45)

    if semester_count == 0:
        print("  No semesters recorded yet.")
    else:
        cgpa = cumulative_quality_points / cumulative_units if cumulative_units else 0
        standing = classify_cgpa(cgpa)
        print(f"  Semesters recorded : {semester_count}")
        print(f"  Total Units        : {cumulative_units}")
        print(f"  Total Quality Pts  : {cumulative_quality_points}")
        print(f"  CGPA               : {cgpa:.2f}")
        print(f"  Standing           : {standing}")
    print("=" * 45 + "\n")


def main():
    print("=" * 45)
    print("   PERSONAL POCKET CGPA CALCULATOR (PPC)")
    print("   Your CGPA, right in your pocket.")
    print("=" * 45)

    cumulative_quality_points = 0
    cumulative_units = 0
    semester_count = 0

    while True:
        print("\nMAIN MENU")
        print("  1. Add a semester's results")
        print("  2. View cumulative CGPA summary")
        print("  3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            qp, units, gpa = enter_semester()
            if units > 0:
                cumulative_quality_points += qp
                cumulative_units += units
                semester_count += 1
        elif choice == "2":
            show_summary(cumulative_quality_points, cumulative_units, semester_count)
        elif choice == "3":
            show_summary(cumulative_quality_points, cumulative_units, semester_count)
            print("Thanks for using PPC. Goodbye!")
            break
        else:
            print("  Invalid option — please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()