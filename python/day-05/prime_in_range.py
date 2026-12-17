def is_prime(num):
    if num < 2:
        return False
    count = 0
    for j in range(2, num):
        if num % j == 0:
            count = count + 1
    return count == 0
start = int(input("Enter a number:"))
end = int(input("Enter a number:"))
for i in range(start, end + 1):
    if is_prime(i):
        print(i)
        
