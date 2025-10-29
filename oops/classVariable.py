
import math

class Circle:
    pi = math.pi # class varible
    def __init__(self,radius):
        self.radius = radius
    def circumference(self):
        return 2 * Circle.pi * self.radius
    def area(self):
        return Circle.pi * self.radius ** 2

circle = Circle(10)
circum = circle.circumference()
areaOfCircle = circle.area()
print(circle.pi)
print(f"{circum:.2f}")
print(f"{areaOfCircle:.2f}")
