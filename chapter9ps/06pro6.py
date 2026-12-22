with open("fi.txt", "r") as f:
    c = f.read()
if ('python' in c):
    print("yes")
else:
    print("no")
