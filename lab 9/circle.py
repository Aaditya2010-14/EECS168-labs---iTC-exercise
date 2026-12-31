from math import pi
from math import sqrt
from math import pow
class circle:
    def __init__(self):
        self.radius = 0
        self.x = 0
        self.y = 0
        self.x1 = 0
        self.y1 = 0
        self.radius1 = 0

    def diameter(self):
        dia = float(self.radius*2)
        return dia

    def area(self):
        area = float(self.radius * self.radius)*pi
        return area

    def dist_to_origin(self):
        dist = float(sqrt((self.x*self.x)+(self.y*self.y)))
        return dist

    def dist_to_center(self):
        dist = float(sqrt(pow((self.x - self.x1),2)+pow((self.y - self.y1),2)))
        return dist

    def is_inside(self):
        if self.x == self.x1 and self.y == self.y1:
            if self.radius >= self.radius:
                return True
            else:
                return True
        else:
            return False

    def is_overlap(self):
        distc = float(sqrt(pow((self.x - self.x1),2)+pow((self.y - self.y1),2)))
        if self.radius1+self.radius == distc:
            return True
        else:
            return False




