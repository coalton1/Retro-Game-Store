class RetroGame:
    def __init__(self, title, console, price, stock, condition="Good"):
        self.title = title
        self.console = console
        self.price = float(price)
        self.stock = int(stock)
        self.condition = condition

    def sell_copy(self, quantity=1):
        if self.stock >= quantity:
            self.stock -= quantity
            return True
        return False

    def restock(self, quantity):
        if quantity > 0:
            self.stock += quantity

    def to_dict(self):
        return {
            "title": self.title,
            "console": self.console,
            "price": self.price,
            "stock": self.stock,
            "condition": self.condition
        }

    def __str__(self):
        return f"{self.title} ({self.console}) | ${self.price:.2f} | Stock: {self.stock} | Cond: {self.condition}"
