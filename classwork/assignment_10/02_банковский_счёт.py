class Account:
    bank, count = "ПитонБанк", 0
    def __init__(self, owner, balance=0):
        self.owner, self.balance = owner, balance
        Account.count += 1
    def deposit(self, amount):
        if amount <= 0: return False
        self.balance += amount; return True
    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance: return False
        self.balance -= amount; return True

a, b = Account("Аня"), Account("Боря", 500)
assert Account.count == 2 and a.bank == b.bank == "ПитонБанк"
assert a.deposit(300) and not a.deposit(-5) and a.balance == 300
assert not b.withdraw(1000) and b.withdraw(200) and b.balance == 300
