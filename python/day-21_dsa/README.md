# Day 21: Sliding Window Techniques (Fixed & Variable)

---

## Topics Learned

- Fixed Sliding Window (`curr = sum(nums[:k])`, slide with `curr + nums[i] - nums[i - k]` in `O(n)` for max sum subarray of size `k`)
- Variable Sliding Window (`left`, `right` pointers with `count` dict state and `while count[ch] > 1` shrink for longest unique substring)
- Answer Tracking (`best = max(best, right - left + 1)` placed outside the `while` shrink loop so only valid windows are recorded)

---

## Practice

- Practice: Python implementations in IDLE covering max sum subarray of size `k` and longest unique substring (`s = "abcabcbb"`)

