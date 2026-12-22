number = int(input("enter a number to check it's prime or not.\n"))
if number <= 1:
    print(f"{number} is neither prime nor composite")
else:
    i = 2
    while (i*i <= number):
        if (number %2 == 0):
            print(f"{number } isn't a prime number.")
            break
        i += 1
    else:
        print(f"{number} is a prime number.")
