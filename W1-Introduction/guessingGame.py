import random

number = random.randint(1, 50)

guess = int(input("Guess a number between 1 and 50: "))

while guess != number:
    if guess > number:
        print("Too high")
    else:
        print("Too low")

    guess = int(input("Guess again: "))

print("Correct!")