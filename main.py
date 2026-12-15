import random
import time

def coin_flip_game():
    while True:
        guess = input("\nHeads or Tails? (h/t): ").strip().lower()
        if guess in ['h','heads']:
            guess = 'heads'
        elif guess in ['t','tails']:
            guess = 'tails'
        else:
            print("Invalid choice. Please type 'heads' or 'tails'. (h/n)")
            continue

        time.sleep(1)
        result = random.choice(['heads', 'tails'])
        print(f"{result.upper()}!")

        if guess == result:
            print("You win!")
        else:
            print("You lose.")

        again = input("\nFlip again? (y/n): ").strip().lower()
        if again not in ['y', 'yes']:
            print("Game over.")
            break

if __name__ == "__main__":
    coin_flip_game()