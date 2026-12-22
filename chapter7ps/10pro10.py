n = int(input("enter the number to print it's multiplication table in reverse order.\n"))
for i in range(10, 0, -1):
    print(f"{n} × {i} = {n*i}.")
