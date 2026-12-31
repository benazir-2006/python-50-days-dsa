class Solution(object):
    def pivot(self, nums):
        left_sum = 0
        right_sum = 0
        total_sum = sum(nums)
        for i in range(0, len(nums)):
            right_sum = total_sum - left_sum - nums[i]
            if left_sum == right_sum:
                return i
            left_sum = left_sum + nums[i]
        return -1
s = Solution()
arr = [2, 3, -1, 8, 4]
s.pivot(arr)
print(s.pivot(arr))
