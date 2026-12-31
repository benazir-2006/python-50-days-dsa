class Solution(object):
    def subarray(self, nums):
        curr_sum = nums[0]
        best_sum = nums[0]
        for i in range(1, len(nums)):
            curr_sum = max(nums[i], curr_sum + nums[i])
            best_sum = max(best_sum, curr_sum)
        return best_sum
s = Solution()
arr = [-4, 2, -1, 5, -3, 6, -2]
s.subarray(arr)
print(s.subarray(arr))
