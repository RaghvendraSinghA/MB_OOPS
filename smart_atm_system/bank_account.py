class BankAccount():

    def __init__(self,name,balance):
        if (balance < 100):
            raise ValueError(
                "Account cannot be created with balance less than 100"  #return didn't worked.
            )

        self.name = name
        self.__balance = balance

    def deposit(self,amount):               #amount can be negative.

        if (amount <= 0):
            print("Invalid amount")
            return

        self.__balance += amount

        print("Transaction completed your total amount is :", self.__balance)

    def withdraw(self,amount):

        if (amount <= 0):
            print("Invalid amount")
            return

        if(self.__balance - amount >= 100):
            self.__balance -= amount
            print("Transaction completed !")
        else:
            print("Insufficient Bank balance !")

    def check_balance(self):
         return self.__balance

    def transfer(self,other_acc,amount):

        if (amount <= 0):
            print("Invalid amount")
            return

        if(self.__balance - amount >= 100):
            other_acc.__balance += amount                # We can use getter and setter at place of _balance
                                                        # bcoz private properties aren't accessible.
            self.__balance -= amount
            print("Transaction completed !")
            print(f"You transfered {amount} to {other_acc.name}")
            print(f"Your remaining balance is : {self.__balance}")
        else:
            print("Insufficient bank balance")



john = BankAccount("john",10000)
jacob = BankAccount("jacob",20000)

john.transfer(jacob,1000)

