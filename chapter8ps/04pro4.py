def recsum(n):
    if (n == 0):
        return 0
    elif (n <= 0):
        return n + recsum(n+1)
    return n + recsum(n-1)
n = int(input("enter number.\n"))
print(recsum(n))
