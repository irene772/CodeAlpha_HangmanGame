import random

WORDS = ["python", "robot", "engineer", "coding", "computer"]

def play_hangman():
    secret_word = random.choice(WORDS)
    guessed_letters = []
    wrong_guesses = 0
    max_wrong_guesses = 6

    print("\nWelcome to Hangman!")
    print("Guess the hidden word one letter at a time.")

    while wrong_guesses < max_wrong_guesses:
        display_word = " ".join(
            letter if letter in guessed_letters else "_"
            for letter in secret_word
        )
        print(f"\nWord: {display_word}")
        print(f"Incorrect guesses left: {max_wrong_guesses - wrong_guesses}")

        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one letter only.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in secret_word):
                print(f"Congratulations! The word was {secret_word}.")
                return
        else:
            wrong_guesses += 1
            print("That letter is not in the word.")

    print(f"Game over! The word was {secret_word}.")

if __name__ == "__main__":
    play_hangman()
