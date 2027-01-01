class Solution(object):
    def sorted(self, nums):
        if len(nums) <= 1:
                return True
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                return False
        return True
s = Solution()
arr = [1, 2, 3, 4, 5]
s.sorted(arr)
print(s.sorted(arr))
                       
