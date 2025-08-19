class BankAccount:
    def __init__(self,owner, balance=0):
        self.owner = owner
        self._balance = balance
        
    @property
    def balance(self):
        return self._balance
    
    def deposit(self,amount):
        if amount > 0:
            self._balance += amount
    def withdraw(self,amount):
        if 0< amount <= self._balance:
            self._balance -= amount
            
acc = BankAccount("John")
acc.deposit(500)
print(acc.balance)
acc.withdraw(200)
print(acc.balance)
        