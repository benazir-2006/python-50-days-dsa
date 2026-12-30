class Solution(object):
    def removeDuplicates(self, nums):
        num = nums[0]
        k = 1
        for i in range(1, len (nums)):
            if nums[i] == nums[i - 1]:
                pass
            else:
                nums[k] = nums[i]
                k = k + 1
        return k

        
