nums = ([20,60,40,30,70])
first = None
second = None
for x in nums:
    if (first is None or x > first):
        second = first
        first = x
    elif x != first and (second is None or x > second):
        second = x
print(second)
