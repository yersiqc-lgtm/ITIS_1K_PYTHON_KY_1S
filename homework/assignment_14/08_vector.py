class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __add__(self, o):
        return Vector(self.x + o.x, self.y + o.y)
    def __mul__(self, k):
        return Vector(self.x * k, self.y * k)
    def __rmul__(self, k):
        return self * k
    def __len__(self):
        return 2
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
    
v = Vector(1, 2)
w = Vector(3, 4)
assert repr(v + w) == "Vector(4, 6)"
assert repr(v * 3) ==  "Vector(3, 6)"
assert repr(3 * v) == "Vector(3, 6)"
assert len(v) ==2
assert (v.x, v.y) == (1, 2)
