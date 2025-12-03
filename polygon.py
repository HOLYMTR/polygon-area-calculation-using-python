class Quadrilateral:
    def __init__(self, s1, s2, s3, s4):
        self.s1 = s1
        self.s2 = s2
        self.s3 = s3
        self.s4 = s4

    def __repr__(self):
        return ("Quadrilateral with side lengths " 
                + str(self.s1) + ", "
                + str(self.s2) + ", "
                + str(self.s3) + ", "
                + str(self.s4))

    
    def area(self):
        return self.s1 * self.s2

quadrilateral = Quadrilateral(5, 3, 5, 3)
print(quadrilateral)
print("Area of rectangle:", quadrilateral.area())
