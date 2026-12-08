class Apple:
    def __init__(self, kind, price):
        self.kind = kind
        self.price = price
    @property
    def kind(self):
        return self.__kind

    @kind.setter
    def kind(self, value):
        self.__kind = value

    @property
    def price(self):
        return self.__price
    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Неверная цена")
        self.__price = value
        self.__convert_price()

    def __convert_price(self):
        self.__usd = self.__price / 100

    @property
    def price_in_dollars(self):
        return self.__usd

a = Apple("Голд", 120)
assert a.kind == "Голд"
a.kind = "Семеринка"
a.price = 250
assert a.price_in_dollars == 2.5

try:
    a.price = -1
except ValueError:
    print("",end="")
else:
    assert False
assert a.price == 250
