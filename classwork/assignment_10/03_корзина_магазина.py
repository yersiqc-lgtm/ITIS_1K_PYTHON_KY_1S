class Product:
    def __init__(self, name, price): self.name, self.price = name, price

class Cart:
    def __init__(self): self.items = []
    def add(self, product, qty=1): self.items.append((product, qty))
    def count(self): return sum(q for p, q in self.items)
    def total(self): return sum(p.price * q for p, q in self.items)
    def remove(self, name):
        for i, (p, q) in enumerate(self.items):
            if p.name == name: self.items.pop(i); return True
        return False
    def __str__(self): return f"Корзина: {self.count()} шт. на {self.total()} руб."

cart = Cart()
assert cart.total() == 0
cart.add(Product("Молоко", 90), 2); cart.add(Product("Хлеб", 50))
assert cart.count() == 3 and cart.total() == 230
assert cart.remove("Хлеб") and not cart.remove("Сыр") and cart.total() == 180
assert str(cart) == "Корзина: 2 шт. на 180 руб."
