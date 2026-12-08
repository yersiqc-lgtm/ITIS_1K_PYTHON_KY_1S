class Juice:
    def __init__(self, juice_name):
        self.juice_name = juice_name

    def get_calories(self):
        return 30
class IceCream:
    def __init__(self, ice_creame_type):
        self.ice_creame_type = ice_creame_type

    def get_calories(self):
        return 60

class Cocktail(Juice, IceCream):
    def __init__(self, juice_name, ice_creame_type):
        Juice.__init__(self, juice_name)
        IceCream.__init__(self, ice_creame_type)

    def get_calories(self):
        return Juice.get_calories(self) + IceCream.get_calories(self)

c = Cocktail("Яблочный", "Пломбир")
assert c.juice_name == "Яблочный"
assert c.ice_creame_type == "Пломбир"
assert c.get_calories() == 90

assert isinstance(c, Juice)
assert isinstance(c, IceCream)
