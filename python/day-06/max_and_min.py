nums = [20,60,40,30,70]
max_val = nums[0]
min_val = nums[0]
for x in nums:
    if x > max_val:
        max_val = x
    if x < min_val:
        min_val = x
print(max_val , min_val)
        
