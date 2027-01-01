# Day 20: Two Pointers Pattern (Opposite Ends, Fast/Slow, Sorted Squares)
---
## Topics Learned

- Opposite-Ends Pair Sum (`left < right`, move `left += 1` if `s < target`, `right -= 1` if `s > target`, `break` on match)
- In-Place Array Reversal (`arr[left], arr[right] = arr[right], arr[left]`, move both pointers inward, avoid infinite loops)
- Fast & Slow Compaction (`fast` scans `0` to `len(nums)-1`, overwrite `nums[slow]` when `nums[fast] != val`, keep `fast += 1` un-indented)
- Squares of a Sorted Array (fill `res` from `pos = len(nums)-1` down to `0` using `abs(nums[left])` vs `abs(nums[right])` with `left <= right`)

## Practice

- Practice: Python IDLE implementations covering pair sum checks, in-place swaps, `nums[:slow]` slicing, and back-to-front square filling

