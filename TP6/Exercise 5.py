class Course:
    def __init__(self, course_name, course_code):
        self.__course_name = course_name
        self.__course_code = course_code
        self.__students = []

    def add_student(self, student):
        self.__students.append(student)

    def remove_student(self, student):

        if student in self.__students:
            self.__students.remove(student)
        else:
            print(f"{student} is not registered for the course.")
    
    def display_students(self):
        
        print(f"Course: {self.__course_name}")
        print(f"Course Code: {self.__course_code}")
        print("\nRegistered Students:")

        for i, student in enumerate(self.__students, start=1):
            print(f"{i}. {student}")

        print(f"\nTotal Students: {self.student_count()}")

    def student_count(self):
        return len(self.__students)

course1 = Course("Python Programming", "CS101")
course2 = Course("Data Structures", "CS102")
course3 = Course("Database Management", "CS103")

course1.add_student("makara")
course1.add_student("Alice")
course1.add_student("Bob")  
course1.add_student("Charlie")
course1.add_student("David")


course1.remove_student("Bob")

course1.display_students()
