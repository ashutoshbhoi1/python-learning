with open("fl.txt", "r") as f:
    c = f.read()
cn = c.replace("donkey", "######")
with open("fl.txt", "w") as f:
    f.write(cn)
