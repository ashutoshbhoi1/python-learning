import random
n = random.randint(1, 100)
a = -1
guesses = 0
while (a != n):
    a = input("enter your guess.\n")
    if (a.isdigit() == 0):
        print("enter only natural number\n")
        continue
    a = int(a)
    guesses += 1
    if (a > n):
        print("lower number please.")
    else:
        print("higher number please.")
print(f"You've guessed the correct number {n} in {guesses} guesses.")
