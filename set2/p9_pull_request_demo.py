 # P1: Student Grade Calculator
# Global variable: grades is shared with the main program.
grades = []


def enter_grades():
    """Ask the user for grades from 0 to 100 and return the list."""
    entered_grades = []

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
                    entered_grades.append(grade)
                    break
                print("Grade must be from 0 to 100.")
            except ValueError:
                print("Invalid grade. Please enter a number.")

    return entered_grades


def calculate_average(grades):
    """Return the average of the grades."""
    return sum(grades) / len(grades)


def get_highest(grades):
    """Return the highest grade."""
    return max(grades)


def get_lowest(grades):
    """Return the lowest grade."""
    return min(grades)


def get_status(grades):
    """Return PASSED or FAILED based on a 75 average."""
    if calculate_average(grades) >= 75:
        return "PASSED"
    return "FAILED"


def display_results(grades):
    if not grades:
        print("No grades yet. Choose option 1 first.")
        return

    print("\n===== STUDENT RESULTS =====")
    print("Grades:", grades)
    print(f"Average: {calculate_average(grades):.2f}")
    print(f"Highest grade: {get_highest(grades):.2f}")
    print(f"Lowest grade: {get_lowest(grades):.2f}")
    print("Status:", get_status(grades))


def main():
    global grades

    while True:
        print("\n===== STUDENT GRADE CALCULATOR =====")
        print("1. Enter Grades")
        print("2. View Results")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            grades = enter_grades()
            print("Grades saved.")
        elif choice == "2":
            display_results(grades)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid menu choice. Select 1, 2, or 3.")


if __name__ == "__main__":
    main()


# A global variable is created outside functions and can be accessed in
# different parts of this program. The global variable here is grades.
# A local variable is created inside a function and is normally available
# only inside that function. For example, entered_grades is local to
# enter_grades(), so other functions cannot use it directly.


 

