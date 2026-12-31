import random

num = random.randint(1, 25)

for i in range(5):
    guess = int(input("Guess a number from 1 to 25: "))
    if guess == num:
        print("Correct!")
        break
    elif guess < num:
        print("Too low")
    else:
        print("Too high")
else:
    print("The correct answer was", num)
