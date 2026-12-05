class Student:
    def __init__(self):
        self.____ = 0  # __marks

    def get_marks(self):
        return self.____

    def set_marks(self, value):
        if 0 <= value <= ____:
            self.__marks = ____
        else:
            print("Invalid marks")

s = Student()
s.____(85)
print("Marks:", s.____())
s.set_marks(____)  # e.g. 150 → invalid