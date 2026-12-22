m1 = int(input("enter marks 1 of 3.\n"))
m2 = int(input("enter marks 2 of 3.\n"))
m3 = int(input("enter marks 3 of 3.\n"))
total = (m1 + m2 + m3) /300 * 100
if (m1 >= 33) and (m2 >= 33) and (m3 >= 33) and (total >= 40):
    print(f"Passed with {total}")
else:
    print(f"Failed ({total})")
