class Solution(object):
    def isPalindrome(self, x):
        temp,rev = x,0
        while x > 0:
            rev = rev * 10 + x % 10
            x //= 10
        if rev == temp:
             return True
        else:
            return False
     
            
       
            
       
