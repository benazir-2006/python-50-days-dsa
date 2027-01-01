class Solution(object):
    def subarray(self, nums, l, r):
        prefix = []
        total = 0
        for i in range(0, len(nums)):
            total = total + nums[i]
            prefix.append(total)
        if l == 0:
            return prefix[r]
        if l > 0:
            return prefix[r] - prefix[l - 1]
s = Solution()
arr = [6, 2, 7, 3, 5, 1]
s.subarray(arr, 1, 3)
print(s.subarray(arr, 1, 3))
print(s.subarray(arr, 2, 5))
