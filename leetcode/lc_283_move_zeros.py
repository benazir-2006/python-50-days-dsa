class Solution(object):
    def moveZeroes(self, nums):
        pos = 0
        for i in range(0, len(nums)):
            if nums[i] != 0:
                nums[pos] = nums[i]
                pos = pos + 1
            else:
                pass
        for j in range(pos, len(nums)):
            nums[j] = 0
              
        
