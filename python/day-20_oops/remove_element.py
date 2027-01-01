nums = [3, 2, 2, 3]
val = 3
slow = 0
fast = 0
while fast < len(nums):#for fast in range(len(nums)):
    if nums[fast] != val:
        nums[slow] = nums[fast]
        slow = slow + 1
    fast = fast + 1
print(slow, nums[:slow])
    
