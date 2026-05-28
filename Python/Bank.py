class BankAccount:

    def __init__(self,name,account_number,balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self,amount):
        self.balance += amount
        print(f"{self.name} deposited: {amount}")
        
    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print(f"{self.name} withdrew: {amount}")

    def display_balance(self):
        print(f'{self.name} account balance is {self.balance}' )
    
    def __str__(self):

        return (
            f"Account Holder: {self.name}\n"
            f"Account Number: {self.account_number}\n"
            f"Balance: {self.balance}"
        )

acc1 = BankAccount("Amie","12345", 5000)
acc1.deposit(2000)
acc1.withdraw(500)
acc1.display_balance()

accounts = [BankAccount("Dena","2356", 4000), BankAccount("Nima","4587",5013), BankAccount("Sary","54789",4500)]

class SavingsAccount(BankAccount):

    def __init__(self, name, account_number, balance):
        super().__init__(name, account_number, balance)

    def interest(self,rate):
        interest = (self.balance*rate) / 100
        self.balance += interest
        print(f"newly added interest is {interest}")

acc2 = SavingsAccount("Am","4567",8500)
acc2.interest(10)
acc2.display_balance()

print(acc1)
