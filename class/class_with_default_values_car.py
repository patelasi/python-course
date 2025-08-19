class Car:
    def __init__(self,brand, color="black"):
        self.brand = brand
        self.color = color
        
    def describe(self):
        print(f"THis car is a {self.color} {self.brand}")

car1 = Car("Toyota")
car2 = Car("Honda","red")

car1.describe()
car2.describe()        