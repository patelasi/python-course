class Student:
    school_name = "ABC highschool"
    
    def __init__(self,name):
        self.name = name
    
    @staticmethod
    def welcome():
        print("Welcome to the school")

Student.welcome()
print(Student.school_name)

s1 = Student("ALice")
print(s1.name)
print(s1.school_name)