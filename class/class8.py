class Car:
    # color = "black"
    @staticmethod
    def start():
        print("Car started.....")
        
    @staticmethod
    def stop():
        print("car stopped")
    
class ToyotaCar(Car):
    def __init__(self,brand):
        self.name = brand
        
class Fortuner(ToyotaCar):
    def __init__(self,type):
        self.type = type
car1 = Fortuner("Diesel")

car1.start()

# car1 = ToyotaCar("fortuner")
# car2 = ToyotaCar("prius")

# print(car1.color)
        