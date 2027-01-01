class Solution(object):
    def majority(self, nums):
        candidate = None
        count = 0
        for x in nums:
            if count == 0:
                candidate = x
            if x == candidate:
                count = count + 1
            else:
                count = count - 1
        return candidate
s = Solution()
arr = [2, 2, 1, 1, 1, 2, 2]
s.majority(arr)
print(s.majority(arr))
