def multiply(n):
    for i in range(1, 11):
        print(f"{n} × {i} = {n*i}")
n = int(input("enter the number to print it's multiplication table.\n"))
multiply(n)
