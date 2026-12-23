nums = [2, 4, 6]
target = 5
freq = {}
count = 0
for num in nums:
    freq[num] = freq.get(num, 0) + 1
    need = target - num
    if need in freq:
        count = count + 1
print(count)
