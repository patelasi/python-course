class persion:
    __name = "anonymous"
    
    def __hello(self):
        print("Hello persion!!!")
    
    def welcome(self):
        self.__hello()
    
p1 = persion()

print(p1.welcome())