import csv
import statistics
import sys






def letter(score):
    if score  >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D" 
    else:
        return "F"


def read_students(filename):
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        students = []
        for row in reader:
        
            try:
                score = int(row['score'])
                current_student ={
                    "name": row['name'],
                    "course": row['course'],
                    "score": score,
                    "grade": letter(score)
                                 
                }
                students.append(current_student)
            except ValueError:
                print(f"Warning: {row['name']} has an invalid score")
                continue
        return students
  




def class_statistics(students):
    scores = []
    for student in students:
        scores.append(student["score"])
    score_mean = statistics.mean(scores)
    score_median = statistics.median(scores)
    highest_student = max(students, key=lambda student: student["score"])
    lowest_student =min(students, key=lambda student: student["score"])
    student_count = len(students)
    return student_count, score_mean, score_median, highest_student, lowest_student


def write_report(students):
    sorted_students = sorted( students,
        key=lambda student: student['score'],
        reverse=True
    )
    with open("report.txt", "w") as file:
        for student in sorted_students:
            file.write(f"{student['name']},{student['score']}, {student['grade']}\n")





def main():
    if len(sys.argv) < 2:
        sys.exit("Usage: python records.py grade.csv .")
    if len(sys.argv) > 2:
            sys.exit("Too many arguments. Provide only one CSV file.")
    if not sys.argv[1].endswith(".csv"):
            sys.exit("invalid file type. Please provide a CSV file")
    try:        
        students = read_students(sys.argv[1])
    except FileNotFoundError:
        sys.exit(f"File not found: {sys.argv[1]}")
    if not students:
            sys.exit("No Valid student records found .")
    student_count, score_mean, score_median, highest_student, lowest_student = class_statistics(students)
    print(f"Students: {student_count}")
    print(f"Mean: {score_mean}")
    print(f"Median: {score_median}")
    print(f"Highest: {highest_student['name']} ({highest_student['score']})")
    print(f"Lowest: {lowest_student['name']} ({lowest_student['score']})")
    write_report(students)

if __name__ == "__main__":
 main()


