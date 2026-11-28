# P2: Main program using the student_utils custom module
import student_utils
from student_utils import calculate_average
from datetime import datetime


def enter_grades():
    grades = []

    while True:
        try:
            count = int(input("How many grades will you enter? "))
            if count > 0:
                break
            print("Please enter at least 1 grade.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    for number in range(1, count + 1):
        while True:
            try:
                grade = float(input(f"Enter grade {number}: "))
                if 0 <= grade <= 100:
                    grades.append(grade)
                    break
                print("Grade must be from 0 to 100.")
            except ValueError:
                print("Invalid grade. Please enter a number.")

    return grades


def main():
    print("===== STUDENT GRADE REPORT =====")
    grades = enter_grades()

    # Demonstrates both import styles:
    # from student_utils import calculate_average
    # import student_utils
    average = calculate_average(grades)
    highest = student_utils.get_highest(grades)
    lowest = student_utils.get_lowest(grades)
    status = student_utils.get_status(grades)

    report_time = datetime.now()

    print("\n===== RESULTS =====")
    print("Grades:", grades)
    print(f"Average: {average:.2f}")
    print(f"Highest grade: {highest:.2f}")
    print(f"Lowest grade: {lowest:.2f}")
    print("Status:", status)
    print("Report generated:", report_time.strftime("%Y-%m-%d %H:%M:%S"))


if __name__ == "__main__":
    main()
