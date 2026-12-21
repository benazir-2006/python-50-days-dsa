color = "red", "gold", "red", "blue", "red", "gold"
freq = {}
for item in color:
    freq[item] = freq.get(item, 0) + 1
    best_item = None
    best_count = 0
for item, count in freq.items():
     if count > best_count:
        best_count = count
        best_item = item
print(best_item, "->", best_count)
