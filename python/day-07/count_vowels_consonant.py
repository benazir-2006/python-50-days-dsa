s = input("Enter the text:").lower()
vowels = 0
consonants = 0
for ch in s:
    if ch.isalpha():
        if ch in('a','e','i','o','u',):
            vowels = vowels + 1
        else:
            consonants = consonants + 1
print("vowels:",vowels)
print("consonants:",consonants)
        
