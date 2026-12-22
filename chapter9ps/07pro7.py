with open("fi.txt", "r") as f:
    c = f.readlines()
for i in range(len(c)):
    if ("python" in c[i]):
        print(f"python at line {i+1}")
        break
else:
    print("I didn't found python")
