class Car:
    def __init__(self, engine_power, color):
        self.colors = {"RED": 1, "BLACK": 2, "WHITE": 3}
        self.set_engine_power(engine_power)
        self.set_color(color)

    def get_engine_power(self):
        return self.__engine_power / 0.7355

    def set_engine_power(self, power):
        self.__engine_power = power * 0.7355

    def get_color(self):
        for color in self.colors:
            if self.colors[color] == self.__color:
                return color

    def set_color(self, color):
        if color not in self.colors:
            raise ValueError("Неверный цвет")
        self.__color = self.colors[color]
c = Car(120, "BLACK")
assert abs(c.get_engine_power()
           - 120) < 1e-8
assert c.get_color() == "BLACK"
c.set_engine_power(100)
c.set_color("RED")
assert c.get_color() == "RED"
assert abs(c.get_engine_power()
           - 100) < 1e-8
# intento colr
try:
    c.set_color("BLUE")
except ValueError:
    pass
else:
    assert False
