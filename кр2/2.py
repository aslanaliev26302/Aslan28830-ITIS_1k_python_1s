class Ticket:
    def init(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return self.price


class StudentTicket(Ticket):
    def init(self, name, price, discount):
        self.name = name
        self.price = price
        self.discount = discount

    def get_price(self):
        return self.price * (1 - self.discount / 100)


class VIPTicket(Ticket):
    def init(self, name, price, fee):
        self.name = name
        self.price = price
        self.fee = fee

    def get_price(self):
        return self.price + self.fee


class Booking:
    def init(self, ticket, quantity):
        self.ticket = ticket
        self.quantity = quantity

    def get_total(self):
        return self.ticket.get_price() * self.quantity

    def str(self):
        return f"{self.ticket.name} x {self.quantity}: {self.get_total():.2f}"

    def eq(self, other):
        if not isinstance(other, Booking):
            return NotImplemented
        return self.get_total() == other.get_total()

    def lt(self, other):
        if not isinstance(other, Booking):
            return NotImplemented
        return self.get_total() < other.get_total()


class TicketOffice:
    def init(self):
        self.bookings = []

    def add(self, ticket, quantity):
        if quantity < 1:
            return False
        self.bookings.append(Booking(ticket, quantity))
        return True

    def get_total(self):
        total = 0
        for b in self.bookings:
            total = total + b.get_total()
        return total


if name == "main":
    s = TicketOffice()
    s.add(Ticket("Балкон", 300), 2)
    s.add(StudentTicket("Зал", 400, 25), 2)
    s.add(VIPTicket("Ложа", 500, 150), 1)

    for b in s.bookings:
        print(b)

    print(s.get_total())
