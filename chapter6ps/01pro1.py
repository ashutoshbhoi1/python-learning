a1 = int(input("enter the first number.\n"))
a2 = int(input("enter the second number.\n"))
a3 = int(input("enter the third number.\n"))
a4 = int(input("enter the fourth number.\n"))
if (a1 >= a2) and (a1 >= a3) and (a1 >= a4):
    print(f"greatest number is {a1}.")
elif (a2 >= a1) and (a2 >= a3) and (a2 >= a4):
    print(f"greatest number is {a2}.")
elif (a3 >= a1) and (a3 >= a2) and (a3 >= a4):
    print(f"greatest number is {a3}.")
else:
    print(f"greatest number is {a4}.")
