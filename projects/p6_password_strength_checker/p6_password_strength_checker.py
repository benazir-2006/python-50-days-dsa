def check_password_strength(pw):
    has_upper = any(c.isupper() for c in pw)
    has_lower = any(c.islower() for c in pw)
    has_digit = any(c.isdigit() for c in pw)
    has_special = any(not c.isalnum() for c in pw)
    long_enough = len(pw) >= 8
    score = sum([has_upper, has_lower, has_digit, has_special, long_enough])
    if score <= 2:
        return "Weak"
    if score <= 4:
        return "Medium"
    return "Strong"
pw = input("Enter password: ")
print(check_password_strength(pw))
