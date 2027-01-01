class Solution(object):
    def majorityElement(self, nums):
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

