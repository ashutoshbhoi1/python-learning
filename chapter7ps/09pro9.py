n = int(input("enter the number of lines.\n"))
for i in range(1, n+1):
    if (i == 1) or (i == n):
        print("*"*n)
    else:
        print(f"*{" "*(n-2)}*")
