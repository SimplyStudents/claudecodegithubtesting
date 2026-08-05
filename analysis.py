"""
analysis.py

A basic analysis of a small set of student test scores.
Computes summary statistics, a simple grade breakdown, and highlights
the top/bottom performers.
"""

import statistics


# Made-up test scores (out of 100) for a class of students
test_scores = {
    "Alice": 92,
    "Bob": 76,
    "Charlie": 84,
    "Diana": 68,
    "Ethan": 55,
    "Fiona": 99,
    "George": 71,
    "Hannah": 88,
    "Ian": 63,
    "Julia": 80,
}


def letter_grade(score):
    """Convert a numeric score to a letter grade."""
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def summarize_scores(scores):
    """Return a dict of summary statistics for a list of numeric scores."""
    return {
        "count": len(scores),
        "mean": statistics.mean(scores),
        "median": statistics.median(scores),
        "stdev": statistics.stdev(scores) if len(scores) > 1 else 0.0,
        "min": min(scores),
        "max": max(scores),
    }


def grade_distribution(scores_by_name):
    """Count how many students earned each letter grade."""
    distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for score in scores_by_name.values():
        distribution[letter_grade(score)] += 1
    return distribution


def main():
    scores = list(test_scores.values())
    stats = summarize_scores(scores)
    distribution = grade_distribution(test_scores)

    top_student = max(test_scores, key=test_scores.get)
    bottom_student = min(test_scores, key=test_scores.get)

    print("=== Test Score Analysis ===\n")

    print("Raw scores:")
    for name, score in test_scores.items():
        print(f"  {name:10s} {score:3d}  ({letter_grade(score)})")

    print("\nSummary statistics:")
    print(f"  Students : {stats['count']}")
    print(f"  Mean     : {stats['mean']:.2f}")
    print(f"  Median   : {stats['median']:.2f}")
    print(f"  Std Dev  : {stats['stdev']:.2f}")
    print(f"  Min      : {stats['min']} ({bottom_student})")
    print(f"  Max      : {stats['max']} ({top_student})")

    print("\nGrade distribution:")
    for grade, count in distribution.items():
        bar = "#" * count
        print(f"  {grade}: {count:2d} {bar}")

    passing = sum(1 for s in scores if s >= 60)
    pass_rate = 100 * passing / len(scores)
    print(f"\nPass rate (>= 60): {pass_rate:.1f}% ({passing}/{len(scores)} students)")


if __name__ == "__main__":
    main()
