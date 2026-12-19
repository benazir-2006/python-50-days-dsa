s = str(input())
left = 0
right = len(s) - 1
palindrome_string = True
while left < right:
    if s[left] != s[right]:
        palindrome_string = False
        break
    left = left + 1
    right = right - 1
print(palindrome_string)
    


