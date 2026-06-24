def calculate_average(scores_list):
    total = 0
    for score in scores_list:
        total += score
    return total / len(scores_list)


def get_grade(average):
    if average >= 70:
        return ("A", "Excellent")
    elif average >= 60:
        return ("B", "Very Good")
    elif average >= 50:
        return ("C", "Good")
    elif average >= 45:
        return ("D", "Pass")
    else:
        return ("F", "Fail")


def rank_students(student_data):
    # Build a list of (name, average, grade, remark)
    results = []
    for name, scores in student_data:
        avg = calculate_average(scores)
        grade, remark = get_grade(avg)
        results.append((name, avg, grade, remark))

    # Sort by average descending using nested loops
    n = len(results)
    for i in range(n):
        for j in range(0, n - i - 1):
            if results[j][1] < results[j + 1][1]:
                results[j], results[j + 1] = results[j + 1], results[j]

    # --- Print ranked table ---
    print(f"{'Position':<10}{'Name':<15}{'Average':<10}{'Grade':<8}{'Remark'}")
    print("-" * 55)
    position = 1
    for name, avg, grade, remark in results:
        print(f"{position:<10}{name:<15}{avg:<10.2f}{grade:<8}{remark}")
        position += 1


student_data = [
    ("Chidera", [78, 85, 90, 72]),
    ("Amara", [60, 55, 65, 70]),
    ("Ngozi", [95, 88, 92, 89]),
    ("Collins", [40, 38, 45, 42]),
    ("Felix", [70, 72, 68, 75]),
]

rank_students(student_data)