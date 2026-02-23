class Rectangle:
    def __init__(self,width,height):
        self.height =height
        self.width =width
    def set_width(self,width):
        self.width = width
    def set_height(self,height):
        self.height = height

class Square(Rectangle):
    def __init__(self,side):
        super().__init__(side,side)

    def set_width(self,width):
        self.width = width
        self.height = width
    def set_height(self,height):
        self.height = height
        self.width = height

def resize_rectangle(rectangle, new_width, new_height):
    rectangle.set_height(new_height)
    rectangle.set_width(new_width)
    return rectangle.width * rectangle.height

repr = Rectangle(2,3)
print("reectangle area: ", resize_rectangle(repr, 4,5))
Square = Square(4)
print("Square area: ", resize_rectangle(Square,4,5))

    

