from Fruit import Fruit
from Vegetable import Vegetable
from Dairy import Dairy

fruit = Fruit("Яблоко", 100)
vegetable = Vegetable("Морковь", 50)
dairy = Dairy("Молоко", 80)

print(fruit.describe())
print(f"Цена: {fruit.get_price()} руб.")
print(vegetable.describe())
print(f"Цена: {vegetable.get_price()} руб.")
print(dairy.describe())
print(f"Цена: {dairy.get_price()} руб.")