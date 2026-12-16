total = 0
n = int(input())
while n>0:
    total = total + n % 10
    n //= 10
print(total)
