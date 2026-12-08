class Rectagle:
    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    def get_width(self):
        return self.__width
    
    def get_height(self):
        return self.__height

    def set_width(self, new_width):
        if new_width > 0:
            self.__width = new_width
        else:
            print("Width must be greater than 0")

    def set_height(self, new_height):

        if new_height > 0:
            self.__height = new_height
        else:
            print("Height must be greater than 0")
    
    def area(self):
        return self.__width * self.__height

    def perimeter(self):
        return 2 * (self.__width + self.__height)

    def __str__(self):
        return (f"\nWidth: {self.__width}\n"
                 f"Height: {self.__height}\n"
                 f"Area: {self.area()}\n"
                 f"Perimeter: {self.perimeter()}\n")  


rec1= Rectagle(5, 10)

print(rec1)