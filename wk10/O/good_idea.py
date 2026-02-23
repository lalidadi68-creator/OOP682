from abc import abstractmethod
class Shape:
    @abstractmethod
    def area(self):
        pass

class Circie(Shape):
    def __init__(self,radius):
        set.radius = radius 
    def area(self):
        return  3.14 * Shape.ra **2
    
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width = width
        self.height = height
    def area(self):
        return  self.width * self.height 
        
def calculaet_area(Shape):
    return  Shape.area()
        
