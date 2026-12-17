def km_to_m(km = 0):
    return km * 1000
def kg_to_g(kg = 0):
    return kg * 1000
def c_to_f(celsius = 0):
    return (celsius * 9 / 5) + 32
def convert_unit(choice, value = 0):
    if choice == 1:
       return km_to_m(value)
    elif choice == 2:
       return kg_to_g(value)
    elif choice == 3:
        return c_to_f(value)
    else:
        return None
print("1.KM to Meter")
print("2.KG to Gram")
print("3.Celsius to Fahrenheit")
choice = int(input("Enter choice(1-3):"))
value = float(input("Enter value:"))
result = convert_unit(choice, value)
if result is not None:
    print("converted value:",result)
else:
    print("Invalid choice:")
