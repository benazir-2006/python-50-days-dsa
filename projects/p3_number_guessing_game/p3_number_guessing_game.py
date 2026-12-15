import random
secret = random.randint(1,20)
attemps = 0
while True:
    guess = int(input("guess(1-20):"))
    attemps = attemps + 1
    if guess > secret:
        print("too high!")
    elif guess < secret:
        print("too low!")
    else:
        print(f"correct in {attemps} tries!")
        break
