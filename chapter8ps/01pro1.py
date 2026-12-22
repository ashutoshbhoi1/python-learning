def greatest(n1, n2, n3):
    if ((n1 >= n2) and (n1 >= n3)):
        return n1
    elif ((n2 >= n1) and (n2 >= n3)):
        return n2
    return n3
n1 = int(input("enter the 1st number.\n"))
n2 = int(input("enter the 2nd number.\n"))
n3 = int(input("enter the 3rd number.\n"))
print(greatest(n1, n2, n3))
