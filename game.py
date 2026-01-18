# Guess the Number Game (Ready-to-Share Version)
# This is a beginner-friendly interactive game
# Players have 3 chances to guess a random number between 1 and 10
# This code uses Python's built-in libraries: random and time

import random  # for generating random numbers
import time    # for adding pauses for better user experience

# Welcome message
print("Welcome to the Guess the Number Game!")
time.sleep(1)  # pause for 1 second

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

# Set the number of attempts
attempts = 3

# Loop through each attempt
for attempt in range(1, attempts + 1):
    # Ask the player to guess a number
    guess = int(input(f"Attempt {attempt} of {attempts}: Guess a number between 1 and 10: "))

    # Check if the guess is correct
    if guess == secret_number:
        print("🎉 Congratulations! You guessed the right number!")
        break  # Exit the loop since the player won
    elif guess < secret_number:
        print("⬆️ Too low! Try a higher number.")
    else:
        print("⬇️ Too high! Try a lower number.")

    # Pause before next attempt
    time.sleep(1)

# If the player didn't guess correctly after all attempts
if guess != secret_number:
    print(f"❌ Sorry! The number was {secret_number}.")

# Ending message
print("Thanks for playing! Share this game with your friends!")