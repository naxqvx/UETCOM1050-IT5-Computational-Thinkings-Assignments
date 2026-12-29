class Account:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, x):
        self.balance += x
    def get_balance(self):
        return self.balance
class SavingAccount(Account):
    def __init__(self, balance, rate):
        super().__init__(balance)
        self.rate = rate
    def add_interest(self):
        self.balance += self.balance * self.rate
balance, rate = map(float, input().split())
sa = SavingAccount(balance, rate)
sa.add_interest()
print(f"{sa.get_balance():.2f}")