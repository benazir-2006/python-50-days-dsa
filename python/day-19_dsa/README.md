# Day 19: Arrays & Core Algorithms (Prefix Sum, Pivot, Kadane's, Boyer-Moore)

---

## Topics Learned

- Prefix Sum (`prefix[r] - prefix[l-1]` for `O(1)` range queries with `l == 0` guard)
- Equilibrium / Pivot Index (`left_sum == total_sum - left_sum - nums[i]`, fallback `-1`)
- Kadane's Algorithm (`curr_sum = max(nums[i], curr_sum + nums[i])`, `best_sum = max(best_sum, curr_sum)`)
- Boyer-Moore Voting Algorithm (`candidate` and `count` cancellation for `> n/2` majority element)

## Practice

- Practice: Python `Solution` class implementations in IDLE covering range sums, pivot lookup, max subarray sum, and majority voting

