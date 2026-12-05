class Shape:
    def area(self):
        print(____)  # e.g. "Undefined"

class Square(____):
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Square:", self.side * ____)

s1 = Shape()
s2 = Square(____)  # e.g. 4
s1.____()
s2.____()  # overridden