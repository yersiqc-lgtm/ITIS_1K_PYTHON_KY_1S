# 
class BankAccount:
    def __init__(self,*, owner: str, balance: int):
        self.owner = owner
        self.__balance = balance

    def deposit(self,*, amount: int) -> bool:
        if type(amount) != int or amount <= 0:
            return False
        self.__balance += amount
        return True

    def withdraw(self,*, amount: int) -> bool:
        if type(amount) != int or amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        return True

    def get_balance(self):
        return self.__balance

    def __str__(self) -> str:
        return f"{self.owner}: {self.__balance} RUB"

    def __eq__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.__balance == other.__balance

    def __lt__(self, other):
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.__balance < other.__balance
if __name__ == "__main__":
    a = BankAccount(owner="Anna",balance= 1000)
    b = BankAccount(owner="B",balance= 1500)
    print(a.deposit(amount=500))
    print(a.withdraw(amount=300))
    print(a.withdraw(amount=2000))
    print(a.deposit(amount=0))
    print(a.deposit(amount=1.5))
    print(a.get_balance())
    print(a)
    print(a == b)
    print(a < b)
    print(a == BankAccount(owner="B",balance= 1200))