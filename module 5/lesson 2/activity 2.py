class BankAccount:

    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []
    
    def deposit(self,amount):
        if amount <= 0:
            print("Invalid Amount")
            return
        self.balance += amount
        self.transactions.append(("Deposit",amount))
        print("Deposit amount", amount)

    def withdraw(self,amount):
        if amount <= 0 or amount > self.balance:
            print("Withdrawal Refused")
            return
        self.balance -= amount
        self.transactions.append(("Withdraw", amount))
        print("Withdrew Amount: ", amount)

    def show_statement(self):
        print("\n----Statement for {self.owner}----")
        for action,amount in self.transactions:
            print(f"{action}:{amount}")
        print("Balance: ", self.balance)

account = BankAccount("Ahmed", 5000)
account.deposit(500)
account.withdraw(100)
account.deposit(-20)
account.withdraw(10000)
account.show_statement()
