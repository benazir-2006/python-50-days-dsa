nums = [1,2,3,2,1]
start = 0
end = (len(nums) - 1)
is_palindrome = True
while start < end:
    if nums[start] != nums[end]:
        is_palindrome = False
        break
    start = start + 1
    end = end -1
print(is_palindrome)
