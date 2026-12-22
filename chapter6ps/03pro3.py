p1 = "free money"
p2 = "click here"
p3 = "subscribe now"
p4 = "earn fast"
msg = input("enter comment.\n")
if (p1 in msg) or (p2 in msg) or (p3 in msg) or (p4 in msg):
    print("scam comment")
else:
    print("safe comment")
