class Solution(object):
    def rev(self, nums, l, r):
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1

    def leftRight(self, nums, k):
        n = len(nums)
        if n <= 1:
            return
        k = k % n
        self.rev(nums, 0, n - 1)
        self.rev(nums, 0, k - 1)
        self.rev(nums, k, n - 1)

s = Solution()
arr = [1, 2, 3, 4, 5, 6, 7]
s.leftRight(arr, 2)
print(arr)
