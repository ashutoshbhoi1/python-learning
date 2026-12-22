with open("fi.txt") as f:
    c1 = f.read()
with open("cfi.txt") as f:
    c2 = f.read()
if (c1 == c2):
    print("yes")
else:
    print("no")
