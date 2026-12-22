"""
1 for snake.
-1 for water.
0 for gun.
"""
import random
computer = random.choice([-1, 1, 0])
you = input("enter your choice...\n")
gamedict = {1: "snake", -1: "water", 0: "gun"}
youdict = {"s": 1, "w": -1, "g": 0}
younum = youdict[you.strip().lower()]
print(f"you chosen {gamedict[younum]}  and computer chosen {gamedict[computer]}.")
if (computer == younum):
    print("it's a draw.")
elif ((computer == -1) and (younum == 1)):
    print("you win!")
elif ((computer == -1) and (younum == 0)):
    print("you lose!")
elif ((computer == 1) and (younum == -1)):
    print("you lose!")
elif ((computer == 1) and (younum == 0)):
    print("you win!")
elif ((computer == 0) and (younum == -1)):
    print("you win!")
elif ((computer == 0) and (younum == 1)):
    print("you lose!")
else:
    print("something went wrong.")

