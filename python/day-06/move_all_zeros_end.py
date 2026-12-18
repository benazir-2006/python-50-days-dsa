nums = [0,1,0,3,12]
i = 0
for x in nums:
    if x:
        nums[i] = x
        i = i + 1
nums[i:] = [0] * (len(nums) -i)
print(nums)
