# Encapsulation - Wrapping data and function into a single unit(object)

#Q.1 create account class with 2attributes balance and accountnumber 
#create method for debit,credit and printing the balance

class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account=acc

        #debit method
    def debit(self,amount):
        self.balance-=amount
        print("Rs.",amount,"was debited")
        print("total balance=",self.get_balance())

        #credit method
    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited")
        print("total balance=",self.get_balance())

        #Final method
    def get_balance(self):
        return self.balance

acc1=Account(40000,12345678)
acc1.debit(4000)
acc1.credit(9000)



#Trigger
#window function
#store procedure
        
