class Solution(object):
    def isHappy(self, n):
        seen = set()
        while n!=1 and n not in seen:
            seen.add(n)
            total = 0
            while n > 0:
                total = total + (n % 10) ** 2 
                n //= 10
            n = total
        if n == 1:
            return True
        else:
            return False
