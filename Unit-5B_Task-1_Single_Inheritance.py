class Person:
    def __init__(self, name):
        self.name = ____

    def show(self):
        print("Name:", self.name)

class Student(____):
    def __init__(self, name, course):
        ____.__init__(self, name)  # or super().__init__(name)
        self.course = ____

    def show_course(self):
        print("Course:", self.course)

s = Student(____, ____)  # e.g. "Anu", "Python"
s.____()
s.____()