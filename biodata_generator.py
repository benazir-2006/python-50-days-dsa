def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def get_age():
    while True:
        raw_age = input("Enter Age: ").strip()
        if raw_age.isdigit() and 1 <= int(raw_age) <= 120:
            return int(raw_age)
        print("Enter a valid age between 1 and 120.")


name = get_non_empty("Enter Name: ")
age = get_age()
college = get_non_empty("Enter College: ")
department = get_non_empty("Enter Department: ")
city = get_non_empty("Enter City: ")
skill = get_non_empty("Enter Key Skill: ")

border = "=" * 40
bio_card = (
    f"\n{border}\n"
    f"{'STUDENT BIO-DATA':^40}\n"
    f"{border}\n"
    f"Name       : {name}\n"
    f"Age        : {age}\n"
    f"College    : {college}\n"
    f"Department : {department}\n"
    f"City       : {city}\n"
    f"Key Skill  : {skill}\n"
    f"{border}\n"
)

print(bio_card)

with open("biodata.txt", "w", encoding="utf-8") as file:
    file.write(bio_card.strip() + "\n")

print("Saved successfully to biodata.txt")
