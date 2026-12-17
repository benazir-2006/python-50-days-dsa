def sum_of_digits(n):
    total = 0
    while n > 0:
        total = total + n % 10
        n //= 10
    return total
result = sum_of_digits(123)
print(result)
