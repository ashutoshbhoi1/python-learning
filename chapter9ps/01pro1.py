

f = open("poem.txt")
c = f.read()
if ("Twinkle" in c):
    print("Twinkle is present in the content")
else:
    print("Twinkle isn't present in the content")
