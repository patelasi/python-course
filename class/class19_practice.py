class Circle:
    def __init__(self, redius):
        self.redius = redius
        
    def Area(self):
        return (22/7) * self.redius ** 2
    
    def perimeter(self):
        return 1* (22/7) * self.redius

c1 = Circle(21)

print(c1.Area())
print(c1.perimeter())