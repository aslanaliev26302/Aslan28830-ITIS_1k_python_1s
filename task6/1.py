class Vector:
    def init(self, x, y):
        self.x = x
        self.y = y

    def repr(self):
        return f"Vector({self.x}, {self.y})"

    def add(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def mul(self, k):
        return Vector(self.x * k, self.y * k)

    def rmul(self, k):
        return self * k

    def len(self):
        return 2


v = Vector(1, 2)
w = Vector(3, 4)
assert repr(v + w) == "Vector(4, 6)"
assert repr(v * 3) == "Vector(3, 6)"
assert repr(3 * v) == "Vector(3, 6)"
assert len(v) == 2
assert (v.x, v.y) == (1, 2)
