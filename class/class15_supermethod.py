class Car:
    def __init__(self,type):
        self.type = type
        
    @staticmethod
    def start():
        print("car started !!")
        
    @staticmethod
    def stop():
        print("car stopped !!!")
        
class ToyataCar(Car):
    def __init__(self,name,type):
        super().__init__(type)
        self.brand = name
        super().start()
        

car1 = ToyataCar("prius","electric")

print(car1.type)