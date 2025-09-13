
class Shape:
    def area(self):
    
    def perimeter(self):
    
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

rect = Rectangle(4, 5)
print("Rectangle Area:", rect.area())
print("Rectangle Perimeter:", rect.perimeter())

square = Square(4)
print("Square Area:", square.area())
print("Square Perimeter:", square.perimeter())
