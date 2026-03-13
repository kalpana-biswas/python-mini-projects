# This line import random values.It allows python to generate random numbers.
import random

# it generate random integer between 1 to 100 .And these random numbers is store in the varible number
number = random.randint(1, 100)
# This variable stores how many guess by the user . and it start from 0.
attempts = 0

print("Welcome to the Number Guessing Game!")
print("Guess a number between 1 and 100")  # These text displays on the screen.
while True:  # This create an infinte loop and it will keep running until we break the loop.
    guess = int(input("Enter your guess: "))
    # Here it will take the input from the user and store the value in  guess.
    attempts += 1

    if guess < number:  # This condition check is the guess smaller than the secret number ? if the guess is smaller the program give a hint.
        print("Too low! Try again.")
    elif guess > number:
        # check the number is too large and give a hint if the number is large.
        print("Too high! Try again.")
    else:
        # if the both conditions are false,the guess must be correct.
        print("Congratulations! You guessed the number.")
        # Its shows how many tries the user needed.
        print("Attempts:", attempts)
        break  # stops the while loop, ending the game.
