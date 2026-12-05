class Shape:
    def area(self):
        print("Undefined")

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        print("Square:", self.side * ____)

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        print("Circle:", 3.14 * self.r * ____)

shapes = [Square(____), Circle(____)]  # e.g. 4, 3
for s in shapes:
    s.____()