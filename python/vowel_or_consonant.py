ch = (input("Enter a single character:")).lower()
if len(ch) == 1 and ch.isalpha():
    if ch in ("a","e","i","o","u"):
        print("vowel")
    else:
        print("consonant")
else:
    print("invalid input! please enter a single alphabet letter.")
    
