with open("bena.txt", "w", encoding = "utf-8") as f:
    f.write("this is beautiful\n")
    f.write("this is apple\n")
with open("bena.txt", "a", encoding="utf-8") as f:
    f.write("this is an aeroplane\n")
with open("bena.txt", "r", encoding = "utf-8") as f:
    content = f.read() #use f.readlines() to see the lines as list
print(content)#use print(content.strip()) if u don't want blank line at the last
