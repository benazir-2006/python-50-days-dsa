class rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
r1 = rectangle(10, 15)
r2 = rectangle(6,10)
print(r1.area())
print(r2.perimeter())
    
