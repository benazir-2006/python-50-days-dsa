contacts = {}
n = int(input("Initial count: "))
for _ in range(n):
    name = input("Name: ").strip().lower()
    phone = input("Phone: ").strip()
    contacts[name] = phone
while True:
    choice = input("Choice (1-Add 2-Search 3-Update 4-Delete 5-List 6-Exit): ").strip()
    if choice == "1":
        name = input("Name: ").strip().lower()
        phone = input("Phone: ").strip()
        contacts[name] = phone
        print("Saved")
    elif choice == "2":
        name = input("Search name: ").strip().lower()
        print("Phone:", contacts.get(name, "Not found"))
    elif choice == "3":
        name = input("Update name: ").strip().lower()
        if name in contacts:
            contacts[name] = input("New phone: ").strip()
            print("Updated")
        else:
            print("Not found")
    elif choice == "4":
        name = input("Delete name: ").strip().lower()
        print("Deleted" if contacts.pop(name, None) else "Not found")
    elif choice == "5":
        for name, phone in contacts.items():
            print(f"{name}: {phone}")
    elif choice == "6":
        break
    else:
        print("Invalid")
