class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
class DiscountProduct(Product):
    def __init__(self, name, price, percent):
        self.name = name
        self.price = price
        self.percent = percent
    def final_price(self):
        self.price *= (100 - self.percent) / 100
        return self.price
name, price, percent = map(str, input().split())
dp = DiscountProduct(name, int(price), int(percent))
print(f"{dp.final_price():.2f}")