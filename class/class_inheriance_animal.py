class Animal:
    def __init__(self,species):
        self.species = species
    def speak(self):
        print("some sounds!!!")
        
class Cat(Animal):
    def __init__(self, name):
        super().__init__("Cat")
        self.name = name
    def speak(self):
        print(f"{self.name} says: Meow!!")
        
cat = Cat("Whisker")
cat.speak()
print(cat.species)
        