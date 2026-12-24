# Day 12 - calculating Big-O Complexity Practice

# 1. Nested Loops
print("--- 1. Nested Loops ---")
nums = [1, 2, 3, 4]
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        print(f"Pair: ({nums[i]}, {nums[j]})")
print("Time Complexity : O(n^2)")
print("Space Complexity: O(1)\n")

# 2. Binary Search
print("--- 2. Binary Search ---")
arr = [2, 5, 8, 12, 16, 23, 38]
target = 23
low, high = 0, len(arr) - 1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        print(f"Found {target} at index {mid}")
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print("Time Complexity : O(log n)")
print("Space Complexity: O(1)\n")

# 3. Dictionary Lookup
print("--- 3. Dictionary Lookup ---")
prices = {"apple": 120, "banana": 40, "mango": 150}
print("Price of mango:", prices["mango"])
print("Time Complexity : O(1) avg")
print("Space Complexity: O(1)\n")

# 4. List Slicing
print("--- 4. List Slicing ---")
items = [10, 20, 30, 40, 50, 60]
sub = items[1:4]
print("Sliced list:", sub)
print("Time Complexity : O(k)  [worst case full copy: O(n)]")
print("Space Complexity: O(k)  [worst case full copy: O(n)]")
