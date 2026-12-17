def fact(n):
    fact = 1
    for i in range(1,n + 1):
        fact = fact * i
    return fact
def ncr(n,r):
    return fact(n) // (fact(r) * fact(n - r))
n = int(input("Enter a number:"))
r = int(input("Enter a number:"))
print(ncr(n,r))
