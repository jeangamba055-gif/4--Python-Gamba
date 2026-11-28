# P7: Student Management System with Classes



# Class 1: Student
class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade  # Private attribute

    # Read the private grade
    def get_grade(self):
        return self.__grade

    # Update the grade with validation
    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Must be between 0 and 100.")

    # Update the student's name
    def update_name(self, new_name):
        if new_name.strip():
            self.name = new_name
            print("Name updated successfully!")
        else:
            print("Name cannot be empty.")

    # Display student information
    def display_info(self):
        print("Student ID:", self.student_id)
        print("Name:", self.name)
        print("Grade:", self.get_grade())
        print()


# Class 2: Subject
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject Code:", self.subject_code)
        print("Subject Name:", self.subject_name)


# Class 3: Section
class Section:
    def __init__(self, section_name, subject):
        self.section_name = section_name
        self.subject = subject
        self.students = []

    # Add students to the section
    def add_student(self, student):
        self.students.append(student)

    # Display all students in the section
    def display_students(self):
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("Section:", self.section_name)
        self.subject.display_subject()

        print("\n===== STUDENT RECORDS =====")
        for student in self.students:
            student.display_info()

        print("Total Students:", len(self.students))


# Create a subject
subject1 = Subject("ELEC4", "Python Programming")

# Create a section
section1 = Section("IV-BSIT-C", subject1)

# Create three student objects
student1 = Student("2026-001", "Juan Dela Cruz", 90)
student2 = Student("2026-002", "Maria Santos", 88)
student3 = Student("2026-003", "Mark Reyes", 85)

# Add students to the section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

# Display original records
print("===== ORIGINAL RECORDS =====")
section1.display_students()

# Update one student's information
print("\n===== UPDATE STUDENT =====")
student1.update_name("Juan Carlos Dela Cruz")
student1.set_grade(95)

# Test invalid grade
print("\n===== INVALID GRADE TEST =====")
student2.set_grade(150)

# Display updated records
print("\n===== UPDATED RECORDS =====")
section1.display_students()
