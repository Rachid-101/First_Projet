import random

secret = random.randint(1, 10)  # Computer chooses a random number between 1 and 10

guess = 0
print("🎲 Guess the number between 1 and 10!")

while guess != secret:
    guess = int(input("Enter your guess: "))
    if not 1 <= guess <= 10:
        print("Please enter a number between 1 and 10.")
    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print("🎉 Correct! The number was", secret)