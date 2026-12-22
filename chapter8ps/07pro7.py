def rem(l, w):
    nl = []
    for item in l:
        if (item != w):
            nl.append(item.strip())
    return nl
l = ["    ashutosh   ", "    harry   ", "rohan"]
print(rem(l, "rohan"))
