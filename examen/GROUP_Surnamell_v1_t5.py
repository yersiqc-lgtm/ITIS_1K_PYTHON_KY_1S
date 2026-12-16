class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def get_price(self):
        return self.price

class DiscountProduct(Product):
    def __init__(self, name, price, discount):
        super().__init__(name, price)
        self.discount = discount
    def get_price(self):
        return self.price * (1 - self.discount / 100)

class WeightedProduct(Product):
    def __init__(self, name, price, weight):
        super().__init__(name, price)
        self.weight = weight

    def get_price(self):
        return self.price * self.weight

class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity

    def get_total(self):
        return self.product.get_price() * self.quantity

    def __str__(self):
        return f"{self.product.name} x {self.quantity}: {self.get_total():.2f}"

    def __eq__(self, other):
        if not isinstance(other, CartItem):
            return NotImplemented
        return self.get_total() == other.get_total()

    def __lt__(self, other):
        if not isinstance(other, CartItem):
            return NotImplemented
        return self.get_total() < other.get_total()
    
class Cart:
    def __init__(self):
        self.items = []

    def add(self, product, quantity) -> bool:
        if type(quantity) != int or quantity < 1:
            return False
        self.items.append(CartItem(product, quantity))
        return True

    def get_total(self):
        return sum(item.get_total() for item in self.items)

if __name__ == "__main__":
    s = Cart()
    p = Product("ЧАЙ", 100)
    print(s.add(p, 2))
    print(s.add(DiscountProduct("КОФЕ", 200, 10), 3))
    print(s.add(WeightedProduct("ЯБЛОКИ", 80, 1.5), 1))
    for item in s.items:
        print(item)
    print(s.get_total())
    print(s.add(p, 0))
    print(s.items[0] < s.items[1])
    print(s.items[0] == s.items[2])
    print(s.add(p, 2))
    print(s.get_total())
