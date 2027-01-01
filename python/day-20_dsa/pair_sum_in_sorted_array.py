arr = [1, 3, 4, 6, 7, 10]
target = 9
left = 0
right = len(arr) - 1
while left < right:
    s = arr[left] + arr[right]
    if s < target:
        left = left + 1
    elif s > target:
        right = right - 1
    elif s == target:
        print(s)
        break
    
