import random

def number_guesss():
    number = random.randint(0,100)
    print("Welcome to number game")
    print("guess between 1 to 100")

    while True:
        guess=int(input("Enter a number"))

        if guess>number:
            print("Too high")
        elif guess<number:
            print("Too low")
        else:
            print("Guessed right")
            break

number_guesss()