class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    def info(self):
        return self.brand + "-" + self.speed
class Car(Vehicle):
    def __init__(self, brand, speed, seats):
        self.brand = brand
        self.speed = speed
        self.seats = seats
    def info(self):
        return self.brand + "-" + self.speed + "-" + self.seats
obj = input()
if obj == "Vehicle":
    brand, speed = map(str, input().split())
    o = Vehicle(brand, speed)
    print(o.info())
else:
    brand, speed, seats = map(str, input().split())
    o = Car(brand, speed, seats)
    print(o.info())