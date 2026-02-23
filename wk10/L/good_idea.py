from abc import abstractmethod
class Shape:
    @abstractmethod
    def resize(self, new_width, mew_height):
        pass
    @abstractmethod
    def area(self):
        pass
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def set_width(self, width):
        self.width = width
    def set_height(self, height): 
        self.height = height

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)
    def resize(self, new_width, new_height):
        self.side = new_width
    def area(self):
        return self.side * self.side

def resize(shape, new_width, new_height):
    shape.resize(new_width,new_height)
    return shape.area()
rect = Rectangle(2, 3)
resize(rect,4,5)
print("rectangle area:", rect.area())
resize = Square()

# print("Rectangle area:", resize(rect, 4, 5)) 
# square = Square(4)
# print("Square area:", resize(square, 5, 6))