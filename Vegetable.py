from Product import Product
class Vegetable(Product):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def describe(self):
        return f"Овощ: {self.name}, Цена: {self.price} руб."

    def get_price(self):
        return self.price