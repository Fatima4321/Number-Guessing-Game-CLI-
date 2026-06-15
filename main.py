import random           

print("================================")
print("     NUMBER GUESSING GAME")
print("================================")

# Generate a random number between 1 and 100
secret_number = random.randint(1, 1000
                               )

# Variable to count the number of attempts
attempts = 0

while True:
    try:
        # Take user input and convert it to an integer
        guess = int(input("Guess a number between 1 and 1000: "))
        attempts += 1

        # Check if the guess is greater than the secret number
        if guess > secret_number:
            print("Too High! Try again.\n")

        # Check if the guess is less than the secret number
        elif guess < secret_number:
            print("Too Low! Try again.\n")

        # If neither condition is true, the guess is correct
        else:
            print("\nCongratulations!")
            print(f"You guessed the correct number: {secret_number}")
            print(f"Total Attempts: {attempts}")
            break

    # Handle invalid inputs such as letters or symbols
    except ValueError:
        print("Invalid input! Please enter a valid number.\n")