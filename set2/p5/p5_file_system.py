
# P5: Student Information File System

FILENAME = "students.txt"

students = []


# Load student records from the file
def load_students():
    global students
    students = []

    try:
        with open(FILENAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    try:
                        student = {
                            "id": data[0],
                            "name": data[1],
                            "course": data[2],
                            "average": float(data[3])
                        }
                        students.append(student)
                    except ValueError:
                        print("Invalid record skipped.")

    except FileNotFoundError:
        print("Student file not found. Creating a new one.")


# Add a student
def add_student():
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty.")
        return

    for student in students:
        if student["id"].lower() == student_id.lower():
            print("Student ID already exists!")
            return

    name = input("Enter Full Name: ").strip()
    course = input("Enter Course/Section: ").strip()

    if not name or not course or "|" in name or "|" in course:
        print("Invalid student information.")
        return

    try:
        average = float(input("Enter General Average: "))

        if average < 0 or average > 100:
            print("Average must be from 0 to 100.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    students.append(student)

    # Append the new record to the file
    with open(FILENAME, "a") as file:
        file.write(
            f"{student_id}|{name}|{course}|{average}\n"
        )

    print("Student added successfully!")


# Display all students
def display_students():
    print("\n===== STUDENT RECORDS =====")

    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nStudent ID:", student["id"])
        print("Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])

    print("\nTotal Students:", len(students))


# Search student by ID
def search_student():
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")


# Update student information
def update_student():
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"].lower() == student_id.lower():

            print("Leave blank to keep the old information.")

            name = input("Enter new name: ").strip()
            course = input("Enter new course/section: ").strip()
            average = input("Enter new average: ").strip()

            if name and "|" in name:
                print("Invalid name.")
                return

            if course and "|" in course:
                print("Invalid course.")
                return

            new_average = student["average"]

            if average:
                try:
                    new_average = float(average)

                    if new_average < 0 or new_average > 100:
                        print("Average must be from 0 to 100.")
                        return

                except ValueError:
                    print("Invalid average.")
                    return

            if name:
                student["name"] = name

            if course:
                student["course"] = course

            student["average"] = new_average

            # Save updated records
            with open(FILENAME, "w") as file:
                for s in students:
                    file.write(
                        f"{s['id']}|{s['name']}|"
                        f"{s['course']}|{s['average']}\n"
                    )

            print("Student updated successfully!")
            return

    print("Student not found.")


# Main menu
def main():
    load_students()

    while True:
        print("\n===== STUDENT INFORMATION SYSTEM =====")
        print("1. Add Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1 to 5.")


if __name__ == "__main__":
    main()
