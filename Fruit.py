from Product import Product
class Fruit(Product):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"Фрукт: {self.name}, Цена: {self.price} руб."

    def get_price(self):
        return self.price