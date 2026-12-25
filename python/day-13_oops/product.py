class product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def discount_price(self, percent):
        return self.price * (1 - percent / 100)
    def display_info(self):
        print(f"product name : {self.name}", f"original price : {self.price}")
p1 = product("mixer", 2000)
p2 = product("grinder",3000)
print(p1.discount_price(10))
p2.display_info()
