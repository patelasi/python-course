class student:
    # name= "karan1"
    college_name= "ABC college"
    name = "anonymous"
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        # print(self)
        # print("Adding new student")
    
    def welcome(self):
        print("Welcome student",self.name)
        
    def get_marks(self):
        return self.marks
    
    
s1 = student("karan",97)
print(s1.name, s1.marks)
s1.welcome()
print(s1.get_marks())


# class Car:
#     color = "blue"
#     brand = "mercedes"
    

# car1 = Car()

# print(car1.color,car1.brand)