def pattern(n):
    if (n == 0):

        return "done"
    print("*"*n)
    return pattern(n-1)
n = int(input("enter the number of lines.\n"))
print(pattern(n))
