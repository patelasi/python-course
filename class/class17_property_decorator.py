class Student:
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math

    
    # def calcPercentange(self):
    #     self.percentage = str((self.phy + self.chem + self.math) / 3) + "%"
    
    @property
    def percentage(self):
        return str((self.phy + self.chem + self.math) / 3) + "%"
        

std1 = Student(98,97,99)

print(std1.percentage)   
std1.phy = 86
print(std1.phy) 

print(std1.percentage) 