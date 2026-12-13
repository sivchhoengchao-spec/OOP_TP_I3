from abc import ABC , abstractmethod
import numpy as np

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):

    def __init__(self, radius):

        if radius <=0:
            raise ValueError("Radius is posible value")
        self.radius = radius

    def area(self):
        return np.pi*(self.radius**2)

    def perimeter(self):
        return np.pi*2*self.radius

class Rectangle(Shape):

    def __init__(self, height, weight):

        if height<=0 or weight<=0:
            raise ValueError("height and base is positable value")

        self.weight = weight
        self.height = height

    def area(self):
        return 2*(self.height + self.weight)

    def perimeter(self):
        return self.height * self.weight

class Triangle(Shape):

    def __init__(self, height, base, side1 , side2):

        if height<=0 or base<=0:
            raise ValueError("height and base is positable value")
        self.height = height
        self.base = base
        self.side1 = side1
        self.side2 = side2

    def area(self):
        return (self.height*self.base)/2

    def perimeter(self):
        return self.side2 + self.base + self.side1


circle = Circle(5)
rectangle = Rectangle(4,6)
triangle = Triangle(4, 3, 5, 5)
    


print("===== Circle =====")
print("Area:", round(circle.area(), 2))
print("Perimeter:", round(circle.perimeter(), 2))

print("\n===== Rectangle =====")
print("Area:", rectangle.area())
print("Perimeter:", rectangle.perimeter())

print("\n===== Triangle =====")
print("Area:", round(triangle.area(), 2))
print("Perimeter:", triangle.perimeter())
