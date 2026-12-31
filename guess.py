import random

num = random.randint(1, 10)
guess = int(input("Guess a number from 1 to 10: "))

if guess == num:
    print("Correct!")
else:
    print("Incorrect!")
