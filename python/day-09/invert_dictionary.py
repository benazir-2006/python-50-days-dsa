prices = {"bangle": 120, "jhumka": 250, "ring": 80}
inverted = {}
for key,value in prices.items():
   inverted[value] = key
print(inverted)
