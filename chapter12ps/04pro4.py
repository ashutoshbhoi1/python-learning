try:
    a = int(input("enter a.\n"))
    b = int(input("enter b.\n"))
    print(a / b)
except ZeroDivisionError as z:
    print("infinite.")
