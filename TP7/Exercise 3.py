class Theory:

    def study_theory(self):
       print("Studying mathematical theory.")

class Practicalcourse:

    def do_practical(self):
        print("Performing practical programming.")

class DataScienceCourse(Theory, Practicalcourse):

    def __init__(self, course_name):
        self.course_name = course_name

    def display_course_info(self):
        print(f"Course: {self.course_name}")
        
course1 = DataScienceCourse("Data Science")


course1.study_theory()
course1.do_practical()
course1.display_course_info()