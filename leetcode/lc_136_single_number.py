class Solution(object):
    def singleNumber(self, nums):
        n = 2 * sum(set(nums)) - sum(nums)
        return n
