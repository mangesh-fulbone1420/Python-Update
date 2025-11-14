
class Account:
    def __init__(self,balance,Account_No):
        self.balance=balance
        self.Account_No=Account_No

    def debit (self,amount):
        self.balance -= amount
        print("Rs",amount,"Amount Debited Successfully")
        print("Current Balance Is : ", self.balance)

    def credit (self,amount):
        self.balance += amount
        print("Rs",amount,"Amount Credited Successfully")   
        print("Current Balance Is : ", self.balance) 

    def get_balance(self):
        return self.balance    
         


obj =Account(100000 , 1234567) 
print("Account Balance Is : ",obj.balance)   
print("Account Number Is : ",obj.Account_No)

obj.debit(5000)
obj.credit(10000)
