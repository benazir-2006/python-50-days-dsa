nums = [2, 1, 5, 1, 3, 2]
k = 2
curr = sum(nums[:k])
best = curr
for i in range(k, len(nums)):
    curr = curr + nums[i] - nums[i - k]
    best = max(best, curr)
print(best)
