class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, x):
        self.balance += x
    def withdraw(self, x):
        if x > self.balance:
            return
        self.balance -= x
owner, initial_balance = map(str, input().split())
ba = BankAccount(owner, float(initial_balance))
n = int(input())
while n != 0:
    cmd, x = map(str, input().split())
    if cmd == "DEPOSIT":
        ba.deposit(float(x))
        n -= 1
    elif cmd == "WITHDRAW":
        ba.withdraw(float(x))
        n -= 1
    else:
        print("Unexpected command! You can only use 'DEPOSIT' or 'WITHDRAW' in your transaction.")
print(f"{ba.balance:.2f}")