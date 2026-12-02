class Cart:
    def __init__(self):
        self.items = {}

    def add(self, name, price, qty=1):
        if name in self.items:
            self.items[name]["qty"] += qty
        else:
            self.items[name] = {"price": price, "qty": qty}

    def remove(self, name):
        self.items.pop(name, None)

    def total(self):
        return sum(i["price"] * i["qty"] for i in self.items.values())

    def count(self):
        return sum(i["qty"] for i in self.items.values())
