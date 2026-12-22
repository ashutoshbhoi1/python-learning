import random
def game():
    return random.randint(1, 100)
score = game()
print(f"your score is {score}")
f = open("highscore.txt")
highscore = f.read()
f.close()

if (highscore == "") or (score == int(highscore)):
    f  = open("highscore.txt", "w")
    f.write(str(score))
    f.close()
