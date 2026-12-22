a = int(input("enter 1st number."))
b = int(input("enter 2nd number."))
if (b == 0):
    raise ZeroDivisionError("can't divite by 0.")
else:
    print(a / b)
