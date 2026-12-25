class car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed
    def accelerate(self, amount):
        self.speed = self.speed + amount
    def brake(self, amount):
        self.speed = max(0, self.speed - amount)
c1 = car("toyota", "th", 0)
c2 = car("tata", "nex", 30)
c1.accelerate(10)
print(c1.speed)
c2.brake(20)
print(c2.speed)
