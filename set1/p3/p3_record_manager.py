# P3: Student Record Manager
# The list keeps the display names; the set tracks normalized names.
students = []
student_names = set()


def add_student():
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    normalized = name.casefold()
    if normalized in student_names:
        print("Student already exists!")
        return

    students.append(name)
    student_names.add(normalized)
    print(f"{name} added successfully.")


def remove_student():
    name = input("Enter the exact student name to remove: ").strip()
    normalized = name.casefold()

    for student in students:
        if student.casefold() == normalized:
            students.remove(student)
            student_names.remove(normalized)
            print(f"{student} removed successfully.")
            return

    print("Student not found.")


def search_student():
    keyword = input("Enter all or part of a name: ").strip().casefold()
    if not keyword:
        print("Search text cannot be empty.")
        return

    matches = [student for student in students if keyword in student.casefold()]
    if matches:
        print("\nSearch results:")
        for student in sorted(matches, key=str.casefold):
            print("-", student)
    else:
        print("No matching student found.")


def display_students():
    print("\n===== STUDENT RECORDS =====")
    if not students:
        print("No students recorded.")
        print("Total students: 0")
        return

    for number, student in enumerate(sorted(students, key=str.casefold), start=1):
        print(f"{number}. {student}")
    print("Total students:", len(students))


def main():
    while True:
        print("\n===== STUDENT RECORD MANAGER =====")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            remove_student()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_students()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Select 1 to 5.")


if __name__ == "__main__":
    main()


# A list stores multiple values in order and allows duplicate values.
# I use the students list to keep the original names for display.
# A set stores unique values and is useful for checking duplicates.
# I use student_names to store lowercase-normalized names, so Juan Cruz
# and juan cruz are treated as the same student.
