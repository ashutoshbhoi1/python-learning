n = int(input("enter a number to print is multiplicationt table.\n"))
table = [n*i for i in range(1, 11)]
print(table)
with open("table.txt", "a") as f:
    f.write(f"Table of {n}: {table}\n")
