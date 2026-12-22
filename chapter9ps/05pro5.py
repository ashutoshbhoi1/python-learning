w = ["dog", "fox", "coding", "python"]
with open("fil.txt", "r") as f:
    c = f.read()
for i in w:
    c = c.replace(i, "#"*len(i))
with open("fil.txt", "w") as f:
    f.write(c)
