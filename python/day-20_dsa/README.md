# Day 20: Two Pointers Pattern (Opposite Ends, Fast/Slow, Sorted Squares)

---

## Topics Learned

- Opposite-Ends Pair Sum (`left < right`, move `left += 1` if `s < target`, `right -= 1` if `s > target`, `break` on match)
- In-Place Array Reversal (`arr[left], arr[right] = arr[right], arr[left]`, move both pointers inward, avoid infinite loops)
- Fast & Slow Compaction (`fast` scans `0` to `len(nums)-1`, overwrite `nums[slow]` when `nums[fast] != val`, keep `fast += 1` un-indented)
- Squares of a Sorted Array (fill `res` from `pos = len(nums)-1` down to `0` using `abs(nums[left])` vs `abs(nums[right])` with `left <= right`)
- LeetCode #167 (Two Sum II) — 1-indexed output `[left + 1, right + 1]`
- LeetCode #11 (Container With Most Water) — greedy shorter-pointer move, `area = width * h`, avoid shadowing `height`
- LeetCode #344 (Reverse String) — skipped / covered via in-place two-pointer swap

## Practice

- Practice: Python IDLE implementations covering pair sum checks, in-place swaps, `nums[:slow]` slicing, back-to-front square filling, LC #167, LC #11, and LC #344

