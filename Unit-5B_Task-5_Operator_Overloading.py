class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def ____(self, other):  # __add__
        return Point(self.x + other.x, self.y + other.y)

    def ____(self):  # __str__
        return f"({self.x}, {self.y})"

p1 = Point(____, ____)
p2 = Point(____, ____)
print(p1 + p2)