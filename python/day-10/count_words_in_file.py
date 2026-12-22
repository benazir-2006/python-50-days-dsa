with open("bena.txt", "w", encoding = "utf-8") as f:
    f.write("crows are black and black is a color\n")
with open("bena.txt", "r", encoding = "utf-8") as f:
    content = f.read()
word = content.split()
print("words:",len(word))
