sentence = "silk bangle and gold bangle and silk thread" .split()
freq = {}
for word in sentence:
    freq[word] = freq.get(word,0) + 1
print(freq)
