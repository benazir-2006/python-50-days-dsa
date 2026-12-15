age = int(input("Enter passenger age: "))
distance = float(input("Enter distance in km: "))

if distance <= 10:
    base_fare = 20
elif distance <= 30:
    base_fare = 50
else:
    base_fare = 100

if age < 12:
    discount_percent = 50
elif age >= 60:
    discount_percent = 30
else:
    discount_percent = 0

discount_amount = (base_fare * discount_percent) / 100
final_fare = base_fare - discount_amount

print("\n--- Ticket Summary ---")
print("Base Fare:", base_fare)
print("Discount:", str(discount_percent) + "%")
print("Final Fare:", final_fare)
