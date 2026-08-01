import random

number = random.randint(1, 100)
attempts = 0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100: ")

while True:
    guess = int(input("Your Guess: "))
    attempts += 1
    if guess < number:
        print("Too low! Try Again.")
    elif guess > number:
        print("Too high! Try Again.")
    else:
        print(f"Congratulations! The number was {number}.")
        print(f"Attempts: {attempts}")