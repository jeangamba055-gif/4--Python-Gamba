
# P8: Inheritance and Polymorphism



# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello! My name is {self.name}.")
        print(f"I am {self.age} years old.")


# Child Class 1: Student
class Student(Person):
    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section

    # Method overriding
    def introduce(self):
        print("\n===== STUDENT =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"Section: {self.section}")
        print("I am a student.")


# Child Class 2: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Method overriding
    def introduce(self):
        print("\n===== TEACHER =====")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Subject: {self.subject}")
        print("I am a teacher.")


# Main Program
def main():
    print("===== INHERITANCE AND POLYMORPHISM =====")
    print("Created by: Christian James S. Abalos")
    print("Section: IV-BSIT-C")

    # Create objects
    person1 = Person("John Cruz", 30)

    student1 = Student(
        "Juan Dela Cruz", 21, "BSIT", "IV-BSIT-C"
    )

    student2 = Student(
        "Maria Santos", 22, "BSIT", "IV-BSIT-C"
    )

    teacher1 = Teacher(
        "Mr. Reyes", 35, "Python Programming"
    )

    teacher2 = Teacher(
        "Ms. Garcia", 40, "Node.js"
    )

    # Polymorphism: different objects in one list
    people = [
        person1,
        student1,
        student2,
        teacher1,
        teacher2
    ]

    # Each object uses its own introduce() method
    for person in people:
        person.introduce()
        print("------------------------------")


if __name__ == "__main__":
    main()


# This program shows inheritance because Student and Teacher
# inherit the common name and age attributes from Person.
# The super().__init__() method initializes these attributes.
# Polymorphism is shown when different objects are placed
# in one list and their introduce() methods are called.
# Each class produces its own introduction using the same method name.
