class WaterTank:
    def __init__(self,*, name: str, level: int):
        self.__name = name
        self.__level = level

    def fill(self, amount: int) -> bool:
        if type(amount) != int or amount <= 0:
            return False

        if self.__level + amount > 200:
            return False

        self.__level += amount
        return True

    def drain(self, amount: int) -> bool:
        if type(amount) != int or amount <= 0:
            return False

        if self.__level - amount < 0:
            return False

        self.__level -= amount
        return True

    def get_level(self):
        return self.__level

    def __str__(self):
        return "{}: {} л".format(self.__name,self.__level)
    def __eq__(self, other):
        if not isinstance(other, WaterTank):
            return NotImplemented
        return self.__level == other.__level

    def __lt__(self, other):
        if not isinstance(other, WaterTank):
            return NotImplemented
        return self.__level < other.__level
       
def main() -> None:
    a = WaterTank(name="Сад", level=120)
    print(a.fill(80),end=", ")
    print(a.drain(50),end=", ")
    print(a.fill(51),end=", ")
    print(a.drain(151),end=", ")
    print(a.fill(True),end =", ")
    print(a.get_level(),end=", ")
    print(a,end=", ")
    print(a == WaterTank(name="Дом",level= 150))
 #start
main()

