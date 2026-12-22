class Ticket:
    def __init__(self,*, name: str, price: int | float) -> None:
        self.name = name
        self.price = price
    def get_price(self) -> int |float:
        return self.price

class StudentTicket(Ticket):
    def __init__(self, *,name:str, price: int | float, discount: int| float) -> None:
        super().__init__(name=name, price=price)
        self.discount = discount

    def get_price(self):
        return self.price * (1 - self.discount / 100)

class VIPTicket(Ticket):
    def __init__(self,*, name: str,price: int| float, fee: int) -> None:
        super().__init__(name=name, price=price)
        self.fee = fee

    def get_price(self) -> int | float:
        return self.price + self.fee

class Booking:
    def __init__(self, ticket, quantity) -> None:
        self.ticket = ticket
        self.quantity = quantity

    def get_total(self) -> int| float:
        return self.ticket.get_price() * self.quantity

    def __str__(self) -> str:
        return f"{self.ticket.name} x {self.quantity}: {self.get_total():.2f}"

    def __eq__(self, other):
        if not isinstance(other, Booking):
            return NotImplemented
        return self.get_total() == other.get_total()

    def __lt__(self, other):
        if not isinstance(other, Booking):
            return NotImplemented
        return self.get_total() < other.get_total()

class TicketOffice:
    def __init__(self):
        self.bookings = []

    def add(self, ticket, quantity):
        if quantity < 1:
            return False

        self.bookings.append(Booking(ticket, quantity))
        return True

    def get_total(self):
        total = 0

        for booking in self.bookings:
            total += booking.get_total()

        return total

def main() -> None:
    if __name__ == "__main__":
    	s = TicketOffice()
    	print(s.add(Ticket(name="Балкон", price=300), 2))
    	print(s.add(StudentTicket(name="Зал", price=400, discount=25), 2))
    	print(s.add(VIPTicket(name="Ложа", price=500, fee=150), 1))

    	for booking in s.bookings:
        	print(booking)
        	
    	print(s.get_total())
    	print(s.bookings[0] == s.bookings[1])
    	print(s.bookings[1] < s.bookings[2])
    	s.add(Ticket(name="Балкон", price=300), 2)
    	print(len(s.bookings))
    	print(s.get_total())
main()