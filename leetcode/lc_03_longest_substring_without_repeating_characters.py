class Solution(object):
    def lengthOfLongestSubstring(self, s):
        count = {}
        left = 0
        best = 0
        for right, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1
            while count[ch] > 1:
                count[s[left]] = count[s[left]] - 1
                left = left + 1
                best = max(best,right - left + 1)
        return best
