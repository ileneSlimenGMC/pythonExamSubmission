# bank account class for assignment

class BankAccount
    def __init__(self, name, balance)
        self.name = name
        self.balance = balance
    
    def get_balance(self)
        return self.balance
    
    def set_balance(self, amount)
        self.balance = amount
    
    def __str__(self)
        return Account  + self.name
    
    # trying to add money with +
    def __add__(self, amount)
        self.balance = self.balance + amount
    
    def __sub__(self, amount)
        if amount  self.balance
            print(not enough money!)
        else
            self.balance - amount
    
    def deposit(self, amount)
        self.balance += amount
    
    def withdraw(self, amount)
        self.balance = self.balance - amount
    
    # def __enter__(self)
    #     return self
    # def __exit__(self, type, value, traceback)
    #     pass

# test my code
account = BankAccount(Alice, 1000)
print(account)
account.deposit(500)
print(Balance, account.balance)

# test operators
account + 100
print(After +100, account.balance)

account - 200
print(After -200, account.balance)

# try to use context manager
try
    with account
        account.deposit(50)
except
    print(context manager not working)