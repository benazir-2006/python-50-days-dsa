class Solution(object):
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1
        while left < right:
            s = numbers[left] + numbers[right]
            if s < target:
                left = left + 1
            elif s > target:
                right = right - 1
            elif s == target:
                return left + 1, right + 1
                break
