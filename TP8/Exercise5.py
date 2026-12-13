class Vector2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(
            self.x + other.x,
            self.y + other.y
        )

    def __sub__(self, other):
        return Vector2D(
            self.x - other.x,
            self.y - other.y
        )

    def __mul__(self, scalar):
        return Vector2D(
            self.x * scalar,
            self.y * scalar
        )


v1 = Vector2D(2, 3)
v2 = Vector2D(4, 5)
v3 = Vector2D(5, 6)

print("v1 =", v1)
print("v2 =", v2)


print("v1 + v2 =", v1 + v2)


print("v1 - v2 =", v1 - v2)


print("v1 * 2 =", v1 * 2)
