class BankAccount():
    def __init__(self, balance):
        self.balance = balance
    
    def deposit(self, amount):
        print (f"Balance after deposit: {self.balance + amount}")
    
    def withdraw(self, amount):
        if amount < self.balance:
            print(f"Balance after withdraw: {(self.balance - amount)}")
        else:
            print (f"Insufficient. Current Balance: {self.balance}")

acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)