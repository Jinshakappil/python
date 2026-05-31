import random

def play_game():
    """Run a single round of the Number Guessing Game."""
    print("\n--- New Game ---")
    print("I'm thinking of a number between 1 and 100 (inclusive).")
    
    target_number = random.randint(1, 100)
    attempts = 0
    guessed = False

    while not guessed:
        user_input = input("Enter your guess: ").strip()

        # Handle empty input or non-numeric input
        try:
            guess = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        attempts += 1

        if guess < 1 or guess > 100:
            print("Please guess a number within the range of 1 to 100.")
        elif guess < target_number:
            print(f"Too low! The secret number is higher than {guess}.")
        elif guess > target_number:
            print(f"Too high! The secret number is lower than {guess}.")
        else:
            guessed = True
            print(f"Congratulations! You've guessed the number {target_number} in {attempts} attempts.")

def main():
    """Main entry point for the game loop."""
    print("Welcome to the Number Guessing Game!")
    
    while True:
        play_game()
        
        play_again = input("\nWould you like to play again? (yes/no): ").lower().strip()
        if play_again not in ['y', 'yes']:
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    main()