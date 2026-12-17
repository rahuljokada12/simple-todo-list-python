

import random

def play_game():
    print("\n🎮 WELCOME TO NUMBER GUESSING GAME!")
    print("I am thinking of a number between 1 and 100.")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7

    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("📉 Too low! Try a higher number.")

            elif guess > secret_number:
                print("📈 Too high! Try a lower number.")

            else:
                print(f"\n🎉 Congratulations! You won!")
                print(f"You guessed it in {attempts} attempts.")
                return

            print(f"Attempts remaining: {max_attempts - attempts}")

        except ValueError:
            print("⚠️ Invalid input! Please enter a valid number.")

    print("\n😢 Game Over!")
    print(f"The correct number was {secret_number}.")


def main():
    while True:
        play_game()

        choice = input("\nDo you want to play again? (yes/no): ").lower().strip()

        if choice != "yes":
            print("\nThanks for playing! Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
