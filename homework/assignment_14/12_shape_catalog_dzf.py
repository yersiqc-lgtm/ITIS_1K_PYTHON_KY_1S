class InvalidSizeError(ValueError):
    pass # noo

class Shape:
    def area(self):
        return None
class Circle(Shape):
    def __init__(self, r):
        self.r = r

    @property
    def r(self):
        return self.__r

    @r.setter
    def r(self, value):
        if not value > 0:
            raise InvalidSizeError("Неверный размер")
        self.__r = value

    def area(self):
        return 3.14 * self.r ** 2

class Square(Shape):
    def __init__(self, a):
        self.a = a

    @property
    def a(self):
        return self.__a

    @a.setter
    def a(self, value):
        if not value > 0:
            raise InvalidSizeError("Неверный размер")
        self.__a = value

    def area(self):
        return self.a ** 2

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
class ShapeCatalog:
    def __init__(self):
        self.shapes = LinkedList()

    def add(self, shape):
        self.shapes.append(shape)

    def total_area(self):
        total = 0
        current = self.shapes.head
        while current is not None:
            total += current.value.area()
            current = current.next
        return total

catalog = ShapeCatalog()
catalog.add(Circle(2))
catalog.add(Square(3))
assert abs(catalog.total_area()
           - 21.56) < 1e-8
try:
    Circle(-1)
except InvalidSizeError:
    pass
else:
    assert False
