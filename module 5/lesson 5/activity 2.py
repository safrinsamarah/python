class BankAccount:

    def __init__(self,owner,balance=0):
        self.owner = owner
        self.__balance = balance
        self.__history = []
    
    def get_balance(self):
        return self.__balance
    
    def deposit(self,amount):
        if amount <= 0:
            print("invalid amount")
            return False
        self.__balance += amount
        self.__history.append(f"Deposit Amount: {amount}")
        return True
    
    def withdraw(self,amount):
        if amount <= 0 or amount > self.__balance:
            print("Withdrawal Refused. Please use a valid amount.")
            return False
        self.__balance -= amount
        self.__history.append(f"Withdrawal Amount; {amount}")
        return True
    
    def transfer(self,other,amount):
        if self.withdraw(amount):
            other.deposit(amount)
            print("Transferred {amount} from {history.owner} to {other.owner}")
    
    def show_history(self):
        print(f"{self.owner} history: {self.__history} | balance; {self.__balance}")

amar = BankAccount("Amar", 5000)
sara = BankAccount("sara", 10000)

amar.deposit(1000)
sara.show_history()
amar.withdraw(2000)
amar.show_history()

amar.transfer(sara, 2000)
amar.show_history()
sara.show_history()