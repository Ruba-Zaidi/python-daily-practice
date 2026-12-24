class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return (3.14 * self.radius * self.radius)

class Rectangle:
        def __init__(self, length, width):
            self.length = length
            self.width = width

        def area(self):
            return(self.length * self.width)

class Square:
        def __init__(self,side):
            self.side = side

        def area(self):
            return( self.side* self.side)

Area = [Circle(8), Rectangle(20, 4), Square(10)]
for a in Area:
     print(a.area())