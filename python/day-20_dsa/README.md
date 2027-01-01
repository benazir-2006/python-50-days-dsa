# Day 20: Two Pointers Pattern (Opposite Ends, Fast/Slow, Sorted Squares)

---

## Topics Learned

- Opposite-Ends Pair Sum (`left < right`, move `left += 1` if `s < target`, `right -= 1` if `s > target`, `break` on match)
- In-Place Array Reversal (`arr[left], arr[right] = arr[right], arr[left]`, move both pointers inward, avoid infinite loops)
- Fast & Slow Compaction (`fast` scans `0` to `len(nums)-1`, overwrite `nums[slow]` when `nums[fast] != val`, keep `fast += 1` un-indented)

## Practice

- Practice: Python IDLE implementations covering pair sum checks, in-place swaps, `nums[:slow]` slicing, back-to-front square filling, LC #167, LC #11, and LC #344

