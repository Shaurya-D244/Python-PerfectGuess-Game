import random

n = random.randint(1, 100)
a = -1
guesses = 0

while (a != n):
    guesses += 1
    a = int(input("Guess the number: "))

    if a < n:
        print("Higher number please.")
    elif a > n:
        print("Lower number please.")
    else:
        print(f"Congratulations! You've guessed the number {n} in {guesses} attempts.")

print("Game Over. Thanks for playing!") 

# GAME: The Perfect Guess

# A simple number guessing game where the player has to guess a randomly generated number between 1 and 100.
# The game provides feedback on whether the guess is too high or too low until the correct number is guessed.
# The game keeps track of the number of attempts and displays it upon a correct guess.


