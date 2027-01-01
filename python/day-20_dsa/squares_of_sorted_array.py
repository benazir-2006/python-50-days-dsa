nums = [-4, -1, 0, 3, 10]
res = [0] * len(nums)
left = 0
right = len(nums) - 1
pos = len(nums) - 1
while left <= right:
    if abs(nums[left]) > abs(nums[right]):
        res[pos] = nums[left] ** 2
        left = left + 1
    else:
        res[pos] = nums[right] ** 2
        right = right - 1
    pos = pos - 1
print(res)
