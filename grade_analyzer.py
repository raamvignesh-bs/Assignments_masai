def process_scores(students):
    """
    Calculates the average score for each student.
    Returns dictionary: { name: average_score }
    """
    averages = {}
    
    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg
    
    return averages


def classify_grades(averages):
    """
    Assigns letter grades based on average.
    Returns dictionary: { name: (average, grade) }
    """
    # Grading thresholds (defined inside function)
    A_THRESHOLD = 90
    B_THRESHOLD = 75
    C_THRESHOLD = 60

    classified = {}

    for name, avg in averages.items():
        if avg >= A_THRESHOLD:
            grade = "A"
        elif avg >= B_THRESHOLD:
            grade = "B"
        elif avg >= C_THRESHOLD:
            grade = "C"
        else:
            grade = "F"
        
        classified[name] = (avg, grade)

    return classified


def generate_report(classified, passing_avg=70):
    """
    Prints formatted report.
    Returns number of students who passed.
    """
    print("===== Student Grade Report =====")

    total_students = len(classified)
    passed_count = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        
        if status == "PASS":
            passed_count += 1
        
        print(f"{name:<10} | Avg: {avg:<6} | Grade: {grade} | Status: {status}")

    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {total_students - passed_count}")

    return passed_count


# ---------------- MAIN BLOCK ----------------
if __name__ == "__main__":
    students = {
        "Alice": [85, 90, 88, 82],
        "Bob": [60, 65, 58, 67],
        "Clara": [95, 92, 98, 100]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)