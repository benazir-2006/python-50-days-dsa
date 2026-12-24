# Day 12: Time & Space Complexity (Big-O Notation)

## Topics to Learn / Covered
- Calculate Big-O of nested loops
- Calculate Big-O of binary search
- Calculate Big-O of dictionary lookup
- Calculate Big-O of list slicing

## Complexity Reference
| Complexity | Core Idea | Common Example | Time | Space |
| :--- | :--- | :--- | :--- | :--- |
| **O(1)** | Constant work regardless of input size | Direct indexing (`nums[0]`), hash lookup | $O(1)$ | $O(1)$ |
| **O(log n)** | Search space cut in half each step | Binary search on sorted data | $O(\log n)$ | $O(1)$ |
| **O(n)** | Scales linearly with input size | Single loop, full copy (`nums[:]`) | $O(n)$ | $O(1)$ / $O(n)$ |
| **O(k)** | Proportional to a slice or subset of size `k` | Slicing (`nums[1:4]`, `nums[1:9]`) | $O(k)$ | $O(k)$ |
| **O(n^2)** | Quadratic growth with input size | Nested loops over pairs | $O(n^2)$ | $O(1)$ |

## Key Terms
- **Brute Force:** Testing all possible candidates directly without optimization.
- **Hashing:** Mapping keys to slots via a hash function for average $O(1)$ lookups (`dict`, `set`).
- **Space Complexity:** Extra memory allocated beyond the input (in-place = $O(1)$, copied slices = $O(k)$ or $O(n)$).

## Practice Summary (`p1_complexity_checks.py`)
1. **Nested Loops (`i`, `j = i + 1`):** Time $O(n^2)$, Space $O(1)$
2. **Binary Search:** Time $O(\log n)$, Space $O(1)$
3. **Dictionary Lookup:** Time $O(1)$ average, Space $O(1)$
4. **List Slicing (`nums[1:4]`):** Time $O(k)$ (worst case $O(n)$), Space $O(k)$ (worst case $O(n)$)

