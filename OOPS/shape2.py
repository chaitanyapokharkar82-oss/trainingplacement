
import math

class Shape:
    def calc_area(self):
        pass

    def calc_peri(self):
        pass


class Circle(Shape):

    def __init__(self, r):
        self.r = r

    def calc_area(self):
        return math.pi * self.r * self.r

    def calc_peri(self):
        return 2 * math.pi * self.r


# Main program
r = 4
c1 = Circle(r)

c_area = round(c1.calc_area(), 2)
c_peri = round(c1.calc_peri(), 2)

print("Area of circle =", c_area)
print("Perimeter of circle =", c_peri)
