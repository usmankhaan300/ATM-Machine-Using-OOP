class Atm:
    def __init__(self):
        self.pin = ""
        self.balance = 0
        

        self.menu()
    
    def menu(self):
        user_input = input('''

Hello what would do you like to procees
                    1. Enter 1 to creat pin
                   2. Enter 2 to deposit
                   3 Enter 3 to withdraw
                    4. Enter 4 to check balance
                     5. Enter 5 to exit''') 
        if user_input=='1':
            self.create_pin()
        elif user_input=='2':
            self.deposit
        elif user_input=='3':
            self.withdraw
        elif user_input=='4':
            self.balance
        else:
            print("BYE")
    def create_pin(self):
        self.pin = input("Create  Your pin")
        print("your pin is set")
    def deposit(self):
        temp = input("Enter your pin")
        if temp == self.pin:
            amount = int(input("Enter the amount"))
            self.balance = self.balance + amount
            print("Deposit Successfull")
        else:
            print("Invalid Pin")
    def withdraw(self):
        temp = input("Enter your pin")
        if temp == self.pin:
            amount = int(input("enter amount you want to withdraw"))
            if amount <= self.balance:
                self.balance = self.balance - amount
                print("your remaining balacne is", self.balance)
            else:
                print("insufficient balance")
        else:
             print("Invalid Pin")
    def check_balance(self):
        temp = input("Enter your pin")
        if temp == self.pin:
            print("your balance", self.balance)
        else:
             print("Invalid Pin")
sbi = Atm()
