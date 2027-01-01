class Solution(object):
    def zero(self, nums):
        pos = 0
        for i in range(0, len(nums)):
            if nums[i] != 0:
                nums[pos] = nums[i]
                pos = pos + 1
            else:
                pass
        for j in range(pos, len(nums)):
          nums[j] = 0
s = Solution()
arr = [0, 1, 0, 3, 12]
s.zero(arr)
print(arr)
