nums = [10,20,30,40,50]
start = 0
end = (len(nums) - 1)
while start < end:
        nums[start],nums[end] = nums[end],nums[start]
        start = start + 1
        end = end - 1
print(nums)
        
