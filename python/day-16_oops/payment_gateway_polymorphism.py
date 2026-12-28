class UPI:
   def pay(self, amount):
       print("paid via UPI:", amount)
class Card:
   def pay(self, amount):
        print("paid via Card:", amount)
class COD:
   def pay(self, amount):
       print("Cash on Delivery:", amount)
def checkout(mode, amount):
    mode.pay(amount)
checkout(UPI(), 200)
checkout(Card(), 500)
checkout(COD(), 300)
    
      
