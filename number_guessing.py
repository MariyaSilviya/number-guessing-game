import random

def number_guessing():
    attempts = 0
    print("Welcome to the Number Guessing Game!")
    print("Enter the difficulty level (easy, medium, hard): ")
    difficulty = input().lower()
    if difficulty == 'easy':
        low,high,max_attempts = 1,50,10
    elif difficulty == 'medium':
        low,high = 1,100
        max_attempts = 7
    elif difficulty == 'hard':
        low,high = 1,500
        max_attempts = 5
    else:
        return print("Invalid difficulty level. Please choose 'easy', 'medium', or 'hard'.")
    
    number_to_guess = random.randint(low, high)
    print(f"I have selected a number between {low} and {high}. You have {max_attempts} attempts to guess it.")
    while attempts < max_attempts:
        try:
            print(f"Attempt {attempts + 1}: Enter your guess: ")
            guess = int(input())
            attempts += 1
            if guess < number_to_guess:
                print("Too low! Try again.")
            elif guess > number_to_guess:
                print("Too high! Try again.")
            else:
                print(f"🎉 Congratulations! You've guessed the number {number_to_guess} in {attempts} attempts!")
                break
        except ValueError:
            print("Invalid input. Please enter a number.")
    else:
        print(f"Game Over! The number was {number_to_guess}.")

number_guessing()