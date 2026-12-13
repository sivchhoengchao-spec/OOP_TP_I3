
class Student:

    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name


class Teacher:

    def __init__(self, teacher_id, name):
        self.teacher_id = teacher_id
        self.name = name


class Course:

    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.teacher = None
        self.students = []

    def assign_teacher(self, teacher):
        self.teacher = teacher
        print(f"Teacher {teacher.name} assigned to {self.course_name}")

    def enroll_student(self, student):
        self.students.append(student)
        print(f"Student {student.name} enrolled successfully!")

    def show_course_information(self):

        print("\n========== COURSE INFORMATION ==========")
        print(f"Course Name: {self.course_name}")
        print(f"Course Code: {self.course_code}")

        if self.teacher is not None:
            print(f"Teacher: {self.teacher.name}")
            print(f"Teacher ID: {self.teacher.teacher_id}")
        else:
            print("Teacher: Not assigned")

        print("\nStudents:")

        if len(self.students) == 0:
            print("No students enrolled!")

        else:
            for student in self.students:
                print(f"ID: {student.student_id}, Name: {student.name}")

        print("========================================")


class University:

    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)
        print(f"Course {course.course_name} added to {self.name}")

    def show_all_courses(self):

        print(f"\n========== {self.name} ==========")

        for course in self.courses:
            print(f"{course.course_name} - {course.course_code}")


student1 = Student("S001", "Chao")
student2 = Student("S002", "Dara")
student3 = Student("S003", "Sok")

teacher1 = Teacher("T001", "John")
teacher2 = Teacher("T002", "David")

course1 = Course("Python Programming", "CS101")
course2 = Course("Data Science", "CS102")

university = University("ITC")

university.add_course(course1)
university.add_course(course2)

course1.assign_teacher(teacher1)
course2.assign_teacher(teacher2)

course1.enroll_student(student1)
course1.enroll_student(student2)

course2.enroll_student(student2)
course2.enroll_student(student3)

course1.show_course_information()
course2.show_course_information()

university.show_all_courses()
