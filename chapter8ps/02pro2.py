def ftc(f):
    return (f - 32) / 1.8
f = int(input("Enter Fahrenheit: "))

print(round(ftc(f), 2))
