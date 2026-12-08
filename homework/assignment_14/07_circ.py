
class Shape:
    def area(self):
        return None

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r ** 2

class Square(Shape):
    def __init__(self, a):
        self.a = a

    def area(self):
        return self.a ** 2

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h
class OtherShape:
    def area(self):
        return 5

def total_area(shapes):
    total = 0
    for shape in shapes:
        total += shape.area()
    return total

shapes = [Circle(2), Square(3),
          Rectangle(2, 5)]
assert shapes[1].area() == 9
assert shapes[2].area() == 10
assert abs(total_area(shapes)- 31.56) < 1e-8
assert total_area([]) == 0
assert total_area([OtherShape()]) == 5
