class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    def info(self):
        return self.brand, self.speed
class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors
    def info(self):
        return (*super().info(), self.doors)
class Bike(Vehicle):
    def __init__(self, brand, speed, gear_type):
        super().__init__(brand, speed)
        self.gear_type = gear_type
    def info(self):
        return (*super().info(), self.gear_type)
c = Car("bmw", 100, 4)
b = Bike("ktm", 200, "manual")
print(c.info())
print(b.info())
