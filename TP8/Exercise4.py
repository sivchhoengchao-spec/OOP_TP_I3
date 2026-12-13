class Student:
    
    def __init__(self, name,student_id, grades):
        self.name = name
        self.student_id = student_id
        self.grades = grades

    def __str__ (self):

        return f"Name :{self.name}, ID: {self.student_id}, Grades: {self.grades}"

    def __len__(self):
        return len(self.grades)

    def __repr__(self):
        return f"Student('{self.name}', '{self.student_id}', {self.grades})"

    def average_grade(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


student1 = Student("John", "S001", [80, 90, 85, 95])

print(student1)

print("Number of grades:", len(student1))

print("Average grade:", student1.average_grade())


print(repr(student1))

    
